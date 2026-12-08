# Neptune Shooter — Game Plan

## Where to play
- On GitHub Pages (public, anyone with the link): https://georgejsp1414.github.io/neptune-shooter/ . It updates whenever the game is saved to GitHub. The finished Story Mode map and terminal texts are built into the game file so it works there.

## Version 1 (a separate, testable copy)
- **Neptune Shooter Version 1** is a copy of the game with everything except the Oceania level. STORY MODE goes straight into Neptune (there's no world picker), and the title screen says VERSION 1 under the name. Arcade, Neptune's Story Mode and all its secrets are the same as the main game.
- It's its own artifact: https://claude.ai/artifact/3D57fVADkTK9XMA9czhXDx (the main game keeps its own link).
- The file is `version1/index.html`, made from `index.html` by running `python3 make_version1.py`. Version 1 isn't rebuilt automatically when the main game changes: run the script again (and republish) only when asked to update Version 1.

## Game modes
- **Arcade:** the wave-survival game (everything below). Wave 1 is crystal monsters only; each wave after that adds a new kind (grey aliens from wave 2, lizards from wave 3, giant spiders from wave 4), all mixed together.
- **Story Mode:** same controls and look, but it follows a storyline (see the Story Mode section at the end). Pressing STORY MODE opens a CHOOSE A WORLD screen: **Neptune** (Level 1, the original map, unchanged) or **Oceania** (Level 2). More worlds can be added to this screen later.

## Where it happens
Deep down inside Neptune, where scientists think it might rain diamonds.

## What you shoot at
Monsters that live in the deep: glowing creatures made of ice or crystal. They should look scary: jagged heads, lots of red eyes, snapping jaws full of fangs, long crystal claws. They hunt you through the maze, they're fast, and if one catches you it's game over.

## How you win
Survive waves of monsters, with a giant crystal boss at the end.

## Who you play
An astronaut in a diamond-armored suit.

## The maze
You have to survive inside a maze. The walls are carved with an unknown alien language, like hieroglyphics. Some of the symbols glow.
- The maze changes into a brand-new layout every new wave.
- Two stories tall, with staircases going up and down. Monsters use the stairs too.
- Windows in the outside walls look out into the dark abyss. Sometimes a scary face is out there watching you. If you stare straight at it, it vanishes.
- No dead ends: every spot has at least two ways out, so nobody (you or the monsters) can hide in a corner.

## Music
A sinister, spooky soundtrack that mixes Ancient Egyptian music with 1980s synth. The tune is sung by a male choir chanting slow held notes like a religious hymn (tenors on the tune, deeper voices a fourth and an octave below), in a long cathedral echo. It replaced the reedy flute.

## How you move
Walk and jump through the maze. (The first idea was floating diamond and ice platforms. The maze replaced them.)

## Camera and aiming
First person: you see out of the astronaut's visor and aim with the mouse.

## Playing without a mouse (keyboard only)
- Arrow keys left/right (or Q / E) turn, R / F look up and down, W/S or up/down arrows walk, A/D step sideways.
- Enter or X fires (hold for rapid fire), Space jumps, K reads, P pauses (Enter or P carries on). Esc still pauses too.

## Playing on an iPad or iPhone (touch screen, no keyboard)
The game switches to touch controls by itself on a touch screen:
- **Walk:** put your left thumb down anywhere on the left half of the screen and drag. A joystick appears under your thumb; the further you push, the faster you walk.
- **Look and aim:** drag your right thumb on the right half.
- **FIRE** (big red button, bottom right): hold it to fire. Slide your thumb while holding it to aim at the same time.
- **JUMP** button next to it.
- **READ** button appears above FIRE when you point at a terminal (it says CODE at the silver terminal, which brings up the on-screen keyboard). Tap the terminal screen to close it.
- **Pause** and **music** buttons at the top centre.
- The title screen shows the touch controls instead of the keyboard keys.
- On a phone the buttons, HUD and mini-map are smaller, and holding the phone upright shows "TURN YOUR PHONE SIDEWAYS" (it plays in landscape).

## Weapons
A laser blaster that fires fast.

## Built so far
- **Step 1 (first playable):** first-person view through the visor, walk and jump across floating ice and diamond platforms, rapid-fire laser, diamond rain, glowing crystal monsters that chase you in waves that get bigger each time, suit health bar, score.

- **Step 2 (maze):** the platforms became a maze with alien glyph walls. You have a helmet lamp, monsters are scarier and find their way to you through the halls, and there are sound effects.
- **Step 3 (shifting maze + music):** the maze shakes and rebuilds itself between waves, there are no dead ends, and there's a made-up soundtrack: a desert-sounding scale, darbuka hand drums and a reedy flute, mixed with an 80s synth bass, a big echoey snare and dark synth pads. It gets a little faster every wave. Press M to turn it on or off.
- **Step 4 (two floors + windows):** faster monsters, getting caught is instant game over (with a jump scare), a second floor joined by two glowing staircases, barred windows looking into the abyss, and creepy faces that watch from the darkness.
- **Step 5 (game modes):** title screen lets you pick Arcade or Story Mode. Story Mode has a much bigger maze that never changes, an intro, and wall terminals you read with K.
- **Step 6 (map editor):** a MAP EDITOR on the title screen (taken off the menu in step 11, once all the terminal texts were written). You can change the Story Mode maze walls on both floors, add, move, turn and delete terminals, and write each terminal's title and text. Changes save by themselves, and Story Mode uses the saved map.
- **Step 22 (octo-aliens and the three-eyed statue):** a new Oceania monster, the octo-alien (a grey alien's head on an octopus's body and arms), in domes 7-8, and a giant statue of a three-eyed alien working at a computer in dome 1.
- **Step 21 (the wheel, the Command dome and the giant octopus):** Oceania's domes now sit in a ring like a wheel, joined by glass tunnels, and you can see the ring and the spokes from inside each dome. In the middle is the Command dome. Reading every log opens the door to it, and inside a giant octopus wakes up for the final boss fight. Skeleton divers are a new monster in domes 5-8.
- **Step 20 (Oceania's monsters):** piranha swarms in domes 1-5 and glowing green sea spirits (drowned astronaut ghosts) in domes 6-11, each with its own death scene. Neptune's monsters stay on Neptune.
- **Step 19 (Oceania, the second world):** Story Mode now asks you to choose a world. Oceania is an ocean planet with a drowned city: 11 domes on the sea floor joined by glass tunnels, with its own maze, 22 logs, underwater look, kelp, coral, bubbles and fish. Neptune is unchanged.
- **Step 18 (new aliens, folding spider legs, lizard teeth):** two new kinds of grey alien (blue-and-white stained glass, and bright light-blue diamond), spider legs spread out normally again and fold in along the body in corridors instead of climbing the walls, and lizards have a rounder mouth full of spiky teeth.
- **Step 17 (spider legs fit the corridors):** spider legs tuck in, then climb the wall if needed, so they never poke through walls.
- **Step 16 (solid monsters and more):** monsters no longer cut through walls or each other, about a third of the grey aliens are clear glass, giant spiders come in four colours, their legs climb up the corridor walls, and the game plays with just a keyboard or on an iPhone.
- **Step 15 (iPad):** touch controls (left-thumb joystick, right-thumb look, FIRE, JUMP, READ, pause and music buttons) so the game plays on an iPad with no keyboard.
- **Step 14 (more special rooms):** a sacrifice room and a giant alien fish tank on layer 6, a glass pod of sleeping aliens wrapped in web on layer 8, and the monkey now hurts monsters it runs through.
- **Step 13 (tank, monkey, statue fights, lizard colours):** a specimen tank with a yellow grey alien on layer 5, a runaway orange monkey on layer 9, the living statue smashes other monsters, and lizards come in nine colours.
- **Step 12 (stone details):** the pyramids show their bricks, and the grey aliens look carved out of rock.
- **Step 11 (hymn, dark jungle, sealed hatches):** a male choir sings the tune like a hymn, the secret jungle is much thicker with pitch-black patches, the Map Editor is gone from the menu, Arcade has all four monster kinds, the letter plates are bigger and glowing metallic red, hatches slam shut behind you, the stone warriors became grey aliens, the statue comes to life if you shoot it, and the lizards are pink.
- **Step 10 (secrets + endings):** you climb into the escape craft and fly off, the sarcophagus is metallic blue and pulls you in if you get too close, a silver terminal on layer 11 takes a password hidden letter by letter on the walls, the password switches off the portal's force field, and the portal leads to a secret blue jungle. The glyphs glow gold from layer 6 and red from layer 10.
- **Step 9 (suit + death scenes):** the suit health bar is back, monsters hurt you instead of killing you straight away, each monster has its own death scene, and the mini-map now works for the whole game.
- **Step 8 (mini-map, new monsters, special rooms):** a mini-map, stone warriors, giant lizards and giant funnel-web spiders, plus an alien statue, a parked UFO, a portal in a force field and a giant sarcophagus.
- **Step 7 (11 layers + escape):** Story Mode is now 11 layers deep and you start at the top. Every staircase down is covered by a hatch that slides open once you've read all the terminals on that layer. Finishing layer 11 brings an escape craft to layer 1, and reaching it wins the game. The Map Editor has a button for every layer.

## Still to decide
- The giant crystal boss: what it looks like, how it fights, and which wave it shows up on.


## Story Mode
- **The lost civilisation:** a race called the **Axikos**. They built a high-tech civilisation on Neptune and then disappeared mysteriously millions of years ago.
- The player does not know this at the start. They have to learn it by reading the computer terminals.
- Starts with the words: "You must uncover the mystery of Neptune's lost civilisation."
- The maze is much larger (about 124 m across instead of 76 m) and it never changes. It's the same layout every time.
- **11 layers deep.** You start on layer 1, the top layer. Each layer has one staircase down to the next.
- **Hatches:** the stairs down from each layer are covered by a hatch. When you've read every computer terminal on that layer, the hatch opens and you can go down. (A layer with no terminals has its hatch open from the start.) Once you're down the stairs, the hatch slams shut behind you, so there's no going back up, and any monsters left on the layer above disappear.
- **The ending:** when you've read every terminal on the bottom layer (layer 11), the game says "You must now reach the escape craft". A small escape craft lands on the top layer, in the start room, and every hatch opens again. Climb all the way back up and reach it to win.
- **Boarding the craft:** when you reach it, the glass canopy swings open, you climb up and drop into the seat behind a glowing dashboard, the canopy shuts, the engines fire, and the craft lifts out of the maze into the stars before the YOU ESCAPED! screen.
- **Glowing glyphs:** the glyphs on the walls glow blue on layers 1-5, golden on layers 6-9, and red on layers 10-11.
- Computer terminals are built into the walls. Point at one and press **K** to bring up a screen of written information. Press K again to close it.
- Each terminal shows its own text (all written by the designer; the Map Editor is no longer on the menu). Terminals are numbered on the map. To start with there are 2 terminals on every layer (22 in all).
- 4 monsters roam the layer you're on. Monsters are solid: they slide along walls instead of cutting through them, they can't walk through each other, and they face the way they're walking until they're close to you.
- **Suit health bar:** your diamond suit starts at 100. A monster that reaches you takes a chunk off it (crystal 20, grey alien 30, lizard 25, spider 35, living statue 35), then backs off for a moment. If you go 5 seconds without getting hit, the suit slowly repairs itself. At 0 it's game over (this works in Arcade too).
- **Death scenes:** each monster kills you its own way.
  - Crystal monster: snaps its jaws right in your face, then shatters your visor.
  - Grey alien: raises its glowing blade, slashes down, and you topple over.
  - Living statue: looms over you, its orb blazes, and it smashes you down.
  - Lizard: lunges, bites, shakes you side to side and drags you down.
  - Giant spider: rears up, strikes with its fangs, and the venom turns everything green as you sink to the floor.
  - The game-over screen says which monster got you.
- **The monsters change as you go down, and get harder to kill:**
  - Layers 1-2: glowing crystal monsters (4 laser hits).
  - Layers 3-5: grey aliens like the ones from films and TV. They come in four kinds, all the same shape with the same glowing blade: carved out of rock (about one in three), clear faceted glass you can see right through (about two in nine), blue-and-white stained-glass panels with dark lead lines, lit from inside like a church window (about two in nine), and bright light-blue diamond with sharp sparkling facets (about two in nine). The rock ones are speckled, cracked grey stone with lumpy, chipped surfaces. All of them are tall and spindly, a huge bulging head, giant black slanted eyes, a tiny mouth, three long fingers, and a glowing energy blade (8 hits). (They used to be stone warriors.)
  - Layers 6-9: large lizards with glowing yellow eyes (12 hits). Each one is a random colour out of nine: pink, yellow, red, green, blue, darker blue, golden, silver or black. They have a rounded snout and a round mouth ringed with long spiky teeth, top and bottom.
  - Layers 10-11: giant spiders based on the Sydney funnel-web: huge fangs pointing down, and they rear up when they're close (18 hits). Each one is glossy blue-black, black, brown or grey. In open space their legs spread out wide as normal. They're wider than the corridors, so in a narrow passage any leg that would hit a wall squeezes in: the front legs fold forward and the back legs fold back, lying along the body and drawing in a little, and at a tight corner they pull in almost straight. The legs never climb the walls, and they spread back out when there's room.
  - Once you have to reach the escape craft, giant spiders are loose on every layer.
- **The orange monkey (layer 9):** an orange monkey with a curly tail lives on layer 9. It wanders about lazily, but whenever you come within about 30 m it shrieks and runs away, always heading for the part of the maze furthest from you, a little faster than you can run. It can't be caught or killed: shooting it just makes it shriek and run even faster for a moment. When it's running flat out it barges straight through any monster in its way, hurting it (3 damage a hit, so four hits kill a lizard). It shows as an orange dot on the mini-map, and it never leaves its layer.
- **Mini-map:** a mini-map in the corner shows the walls, you, the monsters (red dots), the terminals (blue = not read yet, green = read) and the stairs. It works for the whole game, on every layer.
- **Special rooms** (each is a big square room in the maze, shown on the Map Editor). The UFO is just scenery.
  - Layer 2: a large alien statue holding a glowing orb. Shoot it and it comes to life: it shudders, its eyes burn red, the orb turns blood red, and it steps off its pedestal and glides after you (slower than you, 30 hits to destroy, 1500 points). It also attacks the other monsters: any it can see nearby (and closer to it than you are), it lunges after and smashes (6 damage a blow, so a crystal monster goes in one hit and a spider in three). Once destroyed, or left behind on layer 2, it's gone for that game.
  - Layer 3: a UFO parked with its ramp down.
  - Layer 7: a glowing, fiery green portal, stuck behind a force field so you can't go in (until you know the password).
  - Layer 5: a huge glass tank of glowing, milky white fluid, with pipes running up into the ceiling, bubbles rising, and a yellow grey alien floating inside (smooth, not rock). Just scenery.
  - Layer 6: a room for alien sacrifices. A heavy stone table on a stepped platform, with a channel down the middle, old green alien blood stains, iron shackles and a curved ceremonial dagger. Four iron torches burn with flickering blue fire. On a great stone slab against the far wall is a carving of two alien priests raising daggers over an alien lying on the table, watched by a crowd, under a great all-seeing eye. Just scenery.
  - Layer 6 (a second room): a giant glass fish tank full of alien fish: puffy many-eyed fish with glowing lures, see-through jellyfish trailing tentacles, and long spiny three-eyed eel-fish, all swimming in loops among glowing weeds, rocks and bubbles. Just scenery.
  - Layer 8: a giant glass pod, misty green inside, with five aliens standing asleep in a ring, each wrapped round and round in spider silk, with strands of web strung from them to the glass. Their eyes are shut, their heads droop, and they slowly breathe and twitch. Just scenery.
  - Layer 11: a giant ancient Egyptian-style sarcophagus with an alien face, in metallic blue (no gold). Its green eyes glow brighter as you get close. Get within about 3.4 m and the lid swings open, a swirling void pulls you inside, the lid slams shut, and it's game over ("THE SARCOPHAGUS PULLED YOU INSIDE!").
- **The secret password:** **OptimisticNihilism** (18 letters). Each letter is on a big plate of polished metallic red, glowing with a red halo, high on a wall, with its place in the password written under it (1 to 18). Layers 1-7 have two letters each, layers 8-11 have one each. Upper or lower case doesn't matter when you type it.
- **The silver terminal** (layer 11, a silver square on the mini-map): point at it and press K to type the password. It doesn't count as one of the layer's logs. The right password switches off the force field around the portal on layer 7.
- **The secret level:** walk into the portal and you're pulled through into a thick jungle where every tree, leaf and vine is blue. Ahead, a narrow crack in the trees lets you see the pyramids. Some patches of the jungle are so overgrown that they're pitch black inside (only the fireflies glow there). It has blue pyramids in the distance, built from rows of big stone blocks you can see from far away, and a ringed planet in the sky. No monsters, no HUD. The music changes to a slow, dreamy, psychedelic track. The world slowly bends the longer you stay, and after 20 seconds it fades to white and the game ends with "Your mind cannot comprehend this plane of existence....."


## Oceania (Story Mode, Level 2)
- **The world:** an underwater planet. You explore the drowned city of Thalassa, which is 11 domes sitting on the sea floor. Each dome is a maze of city streets under a huge glass dome with a metal frame, and the sea floor, rocks and other domes glowing in the distance can be seen through it. The domes are joined by glass tunnels instead of stairs.
- **How you move between domes:** each dome has an airlock, a round door in a wall with a sign (TUNNEL TO DOME 2, and so on). Its ring glows red while it's locked. Read both logs in the dome and it turns green; walk into it and you go through a glass tunnel across the sea floor, with fish swimming around it, kelp, rocks and something huge passing in the distance, to the next dome. Once you step out, the airlock behind you seals.
- **The wheel:** the 11 domes sit in a big ring on the sea floor, like the rim of a wheel, each joined to the next by a glass tunnel. In the middle, like the hub, is the much bigger **Command dome**, joined to the ring by spoke tunnels. From inside any dome you can see the other domes glowing round the ring, the tunnels between them, and the Command dome's red glow in the middle.
- **The Command dome:** once you've read both logs in dome 11, a sealed door (COMMAND DOME) opens. Walk in and you take the spoke tunnel to the centre. There's no going back through the domes any more.
- **Final boss, the giant octopus:** the Command dome is a round deck around a black-water pit, with consoles, pillars and a glass roof. The octopus sleeps in the pit. As you come in it wakes, with alarms and red lights, and rises up with eyes opening. It has 150 health (shots to its eyes do triple damage), and a health bar shows at the top of the screen. It lifts a tentacle over you (a red circle marks where it will hit) and slams it down, which takes 30 suit. Move out of the circle. It squirts clouds of black ink when it's down to three-quarters, half and a quarter health. If it gets you, it drags you into the deep, and PLAY AGAIN starts the boss fight again rather than the whole world. When it dies it sinks, and the escape craft rises out of the pit; walk to it to win.
- **Look:** dark teal water (you can see about 30 m), city walls of big stone blocks streaked with weed, with barnacles and glowing round portholes. Lights glow aqua near the top, ocean blue in the middle and violet in the deep. The floors are sandy tiles with rippling light from above. Bubbles drift up everywhere, and clumps of swaying kelp and bright coral grow in the corners.
- **Logs:** 22 (two per dome), telling the story of Thalassa's people, who opened the gates, went down into the deep and changed. Claude wrote these as a first draft; the user can replace any of them with their own.
- **Monsters (Oceania has its own):**
  - Domes 1-3: **piranha swarms**. Each swarm is twelve big silver piranhas with red bellies, yellow eyes and snapping underbites full of teeth. They swirl round each other, swim in circles as they come and turn to face you when they're close. Each laser hit kills two fish (6 hits for the whole swarm). They're fast but bite for less (15 suit damage). If they get you, they pile onto your face, biting, and the water flashes red.
  - Domes 4-6: **skeleton divers**, the bones of drowned divers brought back to life by dark magic. Each one is a glowing skeleton in a rotting suit with a brass diving helmet (its portholes glowing purple), lead boots and a rusty harpoon. Purple magic swirls round its ribs and a heart of magic light beats in its chest. They take 10 hits, move at a steady pace and do 25 suit damage. If one gets you, it raises its harpoon and stabs.
  - Domes 7-8: **octo-aliens**: the big bald grey head, huge black slanted almond eyes, tiny nose and slit mouth of a classic grey alien, on the soft purple-grey body and eight curling, writhing arms of an octopus, with pale suckers underneath and a faint green glow. They glide along on their tentacles and lift their front arms towards you when they get close. They take 12 hits, move at normal speed and do 25 suit damage. If one gets you, it leaps onto your visor, wraps its arms round your helmet and squeezes until the glass cracks.
  - Domes 9-11: **sea spirits**, the ghosts of drowned astronauts. They're see-through and glow green: a helmet with a dark visor and two burning eyes, a bulky suit with a backpack and air hoses, arms reaching out for you, and legs that fade into a long trailing wisp. They flicker as they drift, as if not quite there. They take 14 hits, move slowly and hit hard (30 suit damage). If one gets you, it reaches into your helmet, everything goes green and you sink, drowning.
- **The statue in dome 1:** a room in dome 1 holds a giant statue (about 7 m tall) of a three-eyed alien, carved from sea-green stone and crusted with barnacles and swaying weed. Its three eyes (two slanted ones and one in the middle of its forehead) glow aqua. It stands on a two-step plinth, one long arm reaching down to the keys of a stone computer at its side, the other raised towards the sea above. The computer's glowing screen shows a map of the wheel of domes, with the Command dome in red in the middle, and columns of alien writing. It shows as a star on the mini-map.
- **The maze:** made once from a fixed seed and saved into the game file (`OCEANIA_MAP`), so it's the same every time. Neptune's secrets (password letters, silver terminal, portal, special rooms, monkey, faces in the windows) are not in Oceania.
