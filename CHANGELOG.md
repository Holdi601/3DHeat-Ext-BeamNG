# Changelog

## 0.6.0

- **Models look right away from the road.** They were simplified from 25 m beside it. Now each has its full shape
  close up and a simpler one far away, as in the game.
- **More surfaces show their picture.** Repeating pictures were drawn in one average colour. Extract your maps again
  to get this.
- **Looking for new maps no longer slows the PC down.** Big game files are read again only when the game was
  updated.
- **Coming from 0.4.0 or older:** updating inside the old program does not work on Windows. Close it, click the file
  that ends in `windows-x64.zip` under **Assets** on this page, unpack it into a new folder and start it from there.
  Your settings stay. You do this only once: after that, updates install themselves. If you use the 3DHeat app, it
  updates its tools for you.

### Details

- Models in the game's own levels of detail: a model placed often, or one with coarser levels, is written once per
  level with its copies as placements, instead of every copy melted into one mesh. 3DHeat draws each copy in the level
  the game would (`details` sizes in pixels, Torque's formula), Full detail included. Every copy keeps its full model
  near the camera: before, copies past 25 m of the driving were written coarser, and past 60 m at their coarsest.
- Images that repeat across a model are drawn on it (before: their average colour), and cut-out ones are cut out.
- `--no-lod-steps` melts everything into one mesh as before. Needs 3DHeat-GameFiles 1.8.0.
- A check for new maps reads a game's item lists and hashes its big archives again only when the game or the tool changed,
  and no longer holds the PC up while it runs.
- Everything since 0.4.0 is in this version too; the changes of 0.5.0 are listed in `CHANGELOG.md`.

## 0.5.0 (unreleased)

- Detail steps for courses: after a course is written its structures are cut into cells, each a placed kind whose
  finest shape is the course exactly as before and whose coarser shapes (about 1/4, 1/16, 1/64 of the triangles)
  are drawn with distance (3DHeat-GameFiles 1.7.0 `lod-steps`). 3DHeat's Level detail has real steps: Full is the
  course as before, triangle for triangle. `--no-lod-steps` keeps one mesh. Courses written before keep working;
  `python -m heat3d_gamefiles lod-steps <course.glb>` gives them steps.
- An extract that writes an empty or broken .glb (or any other empty file) is no longer recorded as
  installed: the map fails with "<file>: empty or broken glTF, not installed", and the status shows such a
  file already in the levels folder as `changed`, so the program offers to extract it again.
- Textures, tiled ground pictures, decals and their masks keep their colour where alpha is 0 or low when
  shrunk: each channel is resized on its own (Pillow weights an RGBA picture's colour by its alpha, which
  turned masks black).

## 0.4.0

- `plugin.json`: the manifest 3DHeat's Games page reads to know what this tool does, which games it is
  for and how to call it. The release archive carries it and the tool's icon (`icon-64.png`) beside the
  program.
- The shared app (3DHeat extractor kit) with new-content detection: `status --json` reports content
  entries and the install's new items beside the maps, and `check-new [--json] [--auto-extract]` is the
  unattended check that skips the game while it runs or updates and extracts only what is new (never
  replaces files).
- Outputs made before the extract record (`.heat3d-extract.json`) existed are no longer all called
  outdated: when every output is newer than the game files it was made from it counts as current
  (`"untracked": true` in `status --json`), otherwise outdated.

## 0.3.0

- Its own icon: the 3DHeat cube with a text badge for its game (letters in 3DHeat's colours), as the
  program, window, taskbar and docs icon.
- A new window: the 3DHeat look in dark and light (follows the system, switchable), the logo and
  icon, sharp at any display scaling. Four steps: find the game (each requirement with its fix),
  choose (maps ticked when there is something to do, filters, search; jobs with their fields
  inline), work (progress, time left, cancel), done (open in 3DHeat, open the output folder, and
  for a failure what went wrong and what to do, copy details, report a problem).
- No console window on Windows: the program is a window program. From a terminal it still prints
  as before; `heat3d-beamng-cli.cmd` beside it waits for it in a terminal and passes its exit code.
- The update offer in the same look: Update now / Later / Skip this version, and "Update
  automatically" from the dialog.
- CI draws every page and dialog of the window (on Linux under a virtual display) and checks the
  Windows build is a window program.

## 0.2.0

- A standalone program for Windows and Linux (native and Steam/Proton, Steam Deck included; no Python needed),
  built by CI with a `SHA256SUMS` file. Without arguments it opens a window: what is found and what is missing
  (install, 3DHeat GameFiles, disk space), the levels folder, the course around a lap you pick, the level list,
  and updates. `--check --json` and `status --json` for scripts; a course is cut around a lap, so `extract` has
  nothing to extract from the install alone and says so.
- Updates ask first (update now / later / skip this version) unless automatic updates were chosen
  (`--auto-update`, the window's checkbox, or `HEAT3D_AUTO_UPDATE=1`).
- The install is also found in Steam libraries on Linux (native and flatpak), and the user folder of the native
  Linux game and of a Proton prefix.

## 0.1.0

- First version, moved out of 3DHeat GameFiles with its history (GameFiles'
  `course` now runs this tool for a BeamNG lap, and its `identify` asks it
  about BeamNG's files): the ground, roads, placed models and water around a
  BeamNG.drive lap as a 3DHeat course, the level found from the lap. `course`
  takes exactly GameFiles' `course` options; another game's lap exits 2 and
  names the tool for it. New: `levels` says where the game is and lists its
  levels; `identify` names a `.cdae` shape, a `.ter` terrain or a level zip.
  Builds on 3DHeat GameFiles as a library, installed by pip or found beside a
  checkout.
- Installs with one pip line from the release zip, no Git needed (GameFiles comes from its own release zip); a pip install knows its version and updates itself with pip when a newer release is out.
- README: a quick start for new users.

## Docs

Where each feature is documented
([holdi601.github.io/3DHeat-Ext-BeamNG](https://holdi601.github.io/3DHeat-Ext-BeamNG/)):

| Feature | Page |
|---|---|
| Installing, GameFiles, a first run | [Before you start](docs/before-you-start.md) |
| Exporting a course (`course` and its options): the install, the level, ground, roads, models, water | [Course export](docs/course-beamng.md) |
| Finding the install and its levels (`levels`, `--install`) | [Finding the game: levels](docs/levels.md) |
| Naming a BeamNG file (`identify`) | [What is this file: identify](docs/identify.md) |
| The file formats: level archives, `.ter`, `.cdae`, `.dae` | [BeamNG files](docs/reader-beamng.md) |
| BeamNG's content, the formats | [Terms and licence](docs/terms.md) |
| Every option and part name, generated | [Command reference](docs/cli-reference.md) |
| Release checklist for the docs | [Maintaining these docs](docs/maintaining.md) |
