# Neptune Shooter: simple version

Decisions about the simple version (`simple/index.html`). The main game (root `index.html`) is separate and is not changed by any of this.

## Removed from the simple version (code still in the file, easy to restore)
- **Giant Spider Hunt:** its menu button is hidden.
- **The Time Chamber:** its world button is hidden.
- **Write Oceania Terminals:** its menu button is hidden (2026-12-12). Remove `hidden` from the `goOcEd` button's `.mode` div to bring it back.
- **Fleshikors, the dark wizard's maze** (index 3) is skipped. Look for `SKIP_L` near `jungleGoTo`. Mazes show as 1 to 6 of 6.
- **Oceania, dome 4** (the giant black shark dome, index NL-4) is skipped (2026-12-12). Look for `OC_SKIP` near `makeAirlocks`; set it to 0 to bring the dome back. The tunnel from dome 3 leads straight on to the old dome 5. Domes show as 1 to 10. The far view of the wheel leaves out the skipped dome and joins its neighbours with one tunnel. Log counts leave out dome 4's two logs.

## Changes (2026-12-12)
- **Fleshikors maze 4 (the ogre):** drinking from the cauldron now plays a scene of about 3 seconds (`startDrink` / `stepDrink` in JL3). You lean over the rim, scoop the brew up in cupped gloved hands, lift it, take three gulps, then shudder and turn into an ogre. Normal play is paused during it (`JL3.drinking`).
- **The giant ogre's face:** eyeballs with irises and pupils, flared nostrils, a heavy brow, warts, bulging cheeks, and lips. The mouth always hangs a little open (jaw at rest 0.3 rad), with a dark inside and a tongue.
- **Fleshikors maze 3:** the calaveras and alebrijes are no longer dormant. All of them hunt you from the start.
- **Oceania hotel cinema (dome 3):** the screen is smaller (10 x 4.5) and stands on a small stage inside the room, two tiles back from the middle. The three tiles under it are in `featureBlock`, so you and the monsters walk around it. The corridors at the room's edges are left clear.
- **Crabs:** scaled 0.62 to 0.7 (was 1.25 to 1.45), so their legs fit inside a 4 m corridor. Their body is lowered so the feet stay on the floor. `MON_R.crab` is 1.45.
- **Octo-aliens:** `fitArms()` runs every frame. It works out along each arm, and any joint whose segment would end in the floor or a wall bends upwards, so the arms lie along the floor and curl up at walls.
- **Coral man on the mini-map:** once he steps out of his tank and follows you, he shows as a coral-pink dot with a white ring (only on the dome you're both in, and not while he's in a tunnel or dying).
- **HUD total** now shows 6 mazes (Fleshikors) and 10 domes (Oceania). Before, it showed the raw level count.
- **Fleshikors maze 3, monster deaths:** builders can now return an `onDie`, which `spawnMonster` copies into `userData`. Their scenes play from the `corpses` list (`stepCorpses`, run every frame next to `bits`, cleared in `clearActors`).
  - **Calavera:** it shudders, its knees buckle, then it falls apart. Every bone comes loose and clatters to the floor, lying flat. The skull bounces off and rolls away, jaw still clacking. After 3.6 s the bones sink and fade.
  - **Alebrije:** it rears up on its back legs screeching, crashes onto its side and kicks until it goes still, and its eyes dim. Its colours then flare and its body fades, as its spirit flies off as 14 painted butterflies.
- **Fleshikors maze 3, kill scenes:** the calavera and alebrije each have their own branch in the death-scene code.
  - **Calavera (3.0 s):** it rattles up close and raises its glowing machete up and out to the side; you look up at it. It slashes down, with a red and white flash, and you fall onto your side. You end up on the floor looking up at it while it leans over you, cackling, pointing the blade.
  - **Alebrije (2.9 s):** it crouches, then leaps with its wings spread and jaws open, and knocks you flat on your back. It stands over you with its jaws snapping down at your face. Every bite shakes the screen and flashes red. Before this it used the giant lizard's scene, which kept it about 4 m away.
- **Fleshikors speed-up (for iPads):** the jungle mazes drew 4 to 5 million triangles every frame, because every plant in the maze was drawn, even far past the fog (which ends at 44 m).
  - `instMesh` now splits each set of plants into 24 m blocks (`PLANT_CHUNK`, list `plantChunks`). Before every render, `cullPlants` (hooked into `renderer.render`) hides any block that's off-screen or beyond the fog. Mirror cameras get only the distance test.
  - The mirror maze's 36 statues are in the same list.
  - Berries are lower-detail spheres (6x4 segments; there are about 20,000 of them), and fruit is 12x8.
  - Touch screens draw at 1.5x pixel density instead of 2x (`touchScreen`, next to the renderer).
  - **Result:** averaged over all directions, 0.55 to 0.73 million triangles and 150 to 290 draw calls per frame. A frame with culling on matched one without it.
