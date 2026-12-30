"""
A model placed often stays itself in a course, in the game's own levels of detail (3DHeat-GameFiles `placedkinds`):
the same triangles in the same places as the course that melts every copy into one mesh.
"""

from __future__ import annotations

import json

import numpy as np
import pytest

from heat3d_ext_beamng.beamngshape import drawn_to, read_shape
from heat3d_ext_beamng.cli import main
from heat3d_gamefiles import lodcells as L

from .beamng_fixtures import POSTS, build_install, lap_document, post_shape, road_lap


@pytest.fixture(scope="module")
def courses(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("posts")
    game = build_install(tmp / "game", posts=True)
    lap = tmp / "lap.json"
    lap.write_text(json.dumps(lap_document(road_lap())), encoding="utf-8")
    out = {}
    for how, more in (("placed", []), ("melted", ["--no-lod-steps"])):
        path = tmp / f"{how}.glb"
        assert main(["course", str(lap), "--install", str(game), "-o", str(path), "--margin", "30", "--texture-size", "512", *more]) == 0
        out[how] = L.read_glb(path)
    return out


def _corners(doc, b, prim):
    at = prim["attributes"]
    p = L._raw(doc, b, at["POSITION"]).astype(np.float64)
    return p[L._raw(doc, b, prim["indices"]).reshape(-1)].reshape(-1, 9)


def _sorted(rows):
    rows = np.round(rows, 2) + 0.0
    return rows[np.lexsort(rows.T[::-1])]


def test_the_copies_are_the_triangles_the_melted_course_has(courses):
    doc, b = courses["placed"]
    # In two groups by size (1 to 1.4 and 1.5 to 1.8), the bigger ones keeping their shape further out.
    nodes = [n for n in doc["nodes"] if n.get("extras", {}).get("kind") == "post"]
    shape = read_shape(post_shape())
    assert [n["extras"]["count"] for n in nodes] == [5, 4]
    for n, size in zip(nodes, (1.2, 1.65)):
        x = n["extras"]
        assert x["drawAs"] == "structure" and n["mesh"] == nodes[0]["mesh"]
        assert x["triangles"] == [512, 128, 32] and x["levels"] == ["300 px", "120 px", "40 px"]
        # The game's own distances, and none of it an extractor's simplification.
        assert x["lodDistances"] == pytest.approx([drawn_to(shape, d) * size for d in shape.levels()[:2]], abs=0.01)
        assert "lodSource" not in x
    node = nodes[0]
    rows = []
    for n in nodes:
        at = n["extensions"]["EXT_mesh_gpu_instancing"]["attributes"]
        rows.append(np.stack([L._raw(doc, b, at[f"_ROW{r}"]) for r in range(3)], axis=1).astype(np.float64))
    rows = np.concatenate(rows)
    prim = doc["meshes"][node["mesh"]]["primitives"][0]
    local = _corners(doc, b, prim).reshape(-1, 3)
    placed = np.concatenate([(local @ m[:, :3].T + m[:, 3]).reshape(-1, 9) for m in rows])

    old, ob = courses["melted"]
    assert not any("extensions" in n for n in old["nodes"])
    part = next(m for m in old["meshes"] if "post_mat" in m["name"])
    melted = _corners(old, ob, part["primitives"][0])
    assert len(placed) == len(melted) == 512 * len(POSTS)
    # The same corners: each turn of a triangle's corners the same way round.
    turn = lambda t: np.stack([np.roll(r, -3 * min(range(3), key=lambda k: tuple(r[k * 3 : k * 3 + 3]))) for r in np.round(t, 2) + 0.0])  # noqa: E731
    assert np.abs(_sorted(turn(placed)) - _sorted(turn(melted))).max() < 0.011
    assert not any("post_mat" in m["name"] for m in doc["meshes"])


def test_a_repeating_image_is_drawn_now(courses):
    doc, b = courses["placed"]
    node = next(n for n in doc["nodes"] if n.get("extras", {}).get("kind") == "post")
    prim = doc["meshes"][node["mesh"]]["primitives"][0]
    material = doc["materials"][prim["material"]]
    texture = doc["textures"][material["pbrMetallicRoughness"]["baseColorTexture"]["index"]]
    assert doc["samplers"][texture["sampler"]]["wrapS"] == 10497
    assert L._raw(doc, b, prim["attributes"]["TEXCOORD_0"])[:, 0].max() > 3


def test_ground_and_single_models_stay_as_they_were(courses):
    doc, _ = courses["placed"]
    names = [n["name"] for n in doc["nodes"]]
    assert any(n.startswith("ground:road") for n in names) and any(n.startswith("ground:terrain") for n in names)
    assert any(n.startswith("structure:barriers rail_mat") for n in names)
    assert [n["extras"]["kind"] for n in doc["nodes"] if n.get("extras", {}).get("drawAs")] == ["post", "post"]


def test_distances_are_the_games():
    # Torque3D: pixels = radius / distance x focal length x (height / 300). 1080 high, 60 degrees: 935.3 and 3.6.
    shape = read_shape(post_shape())
    assert shape.radius == 1.0
    assert drawn_to(shape, 0) == pytest.approx(935.307 * 3.6 / 300, rel=1e-4)
    assert drawn_to(shape, 1) == pytest.approx(935.307 * 3.6 / 120, rel=1e-4)
