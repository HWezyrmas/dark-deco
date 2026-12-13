# Asset sizes

Every art file arrives at about the same size (PixelLab and ChatGPT both output ~256 px), so the files say nothing about how big things are.
**`data/asset_sizes.json` is the source of truth for how big every world asset is in the game.** `docs/art/size_lineup.png` shows the whole table at true scale next to the hero; regenerate it with `python3 tools/art/lineup.py` (run from the repo root) after any change.

## Scale
- **22 game px per metre.** Reference: the Warden is 1.85 m = 41 game px, as he is drawn in the web game (59 px visible frame x `SPR_SCALE` .7).
- The view (`ZOOMV` 345 game px across the short side) shows about 15.7 m.
- Godot uses the same numbers: game px = `round(size_m * 22)`.

## How to scale a file
1. Trim transparent edges (for strips, measure the first frame, or `show_frame`).
2. Scale the trimmed image so the side named by `fit` (`h` or `w`) equals `h_m` or `w_m` x 22, keeping the aspect ratio. Box filter down, nearest up.
3. Never go below `min_px` (small pickups stay readable).
4. Place it by `anchor` (`feet`/`base` = bottom centre, `center`), collide with `foot_m` ([width, depth] in metres), draw on `layer` (`ground` under actors, `prop`, `actor`, `tall` = can cover actors and should fade when a hero is behind it, `fx`).
5. Kits (`kits` in the table) were cut at one scale: scale every piece by 22 / `src_px_per_m`.
6. `variant_of` (damaged, broken, open, firing) must use the same size as its original so it swaps in place.
7. `not_world_scaled` lists textures, skies and UI, which are sized some other way (noted per entry).

## Rules for Claude (web build and Godot port)
- **No world asset goes into the game without a row in `data/asset_sizes.json`.** When new art arrives, add its row and regenerate the lineup in the same change.
- If you can't tell how big something should be from the brief or the art, **ask Hamza** (give him the lineup and your guess); don't guess silently.
- Rows marked `in game` are measured from the web build; keep them unless Hamza changes them. Other sizes are first drafts (13 Dec 2026) waiting for Hamza's check; when he corrects one, change the row and regenerate.

## Known scale gaps (13 Dec 2026)
- The web game's raid enemies and rooftop props are small next to the base-mode art: the shadow imp is 1.2 m, the rooftop hut 2.0 m and the water tower 2.65 m, while the zombies are 1.7-2.5 m and the base builds 2-5 m. Decide with Hamza whether the old props grow in the port or stay as they are.
- The Lamplighter is 1.55 m against the Warden's 1.85 m in the web build; confirm that is intended.
- The base prototype (`proto/base/`) uses 16 px build tiles, which predate this table (16 px = 0.73 m). Re-derive tile size from the build footprints when the base mode moves to Godot.
