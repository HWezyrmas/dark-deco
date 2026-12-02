# Dark Deco: sound effect prompts (jazz noir fusion)

Written 2 Dec 2026 for Hamza to generate every sound in the game with a text-to-sound tool (ElevenLabs Sound Effects works best; set the duration it asks for to the one given). Music prompts are at the end.

**Status (2 Dec 2026): sections 1-11 and most of 12-13 are generated; the rest are listed at the top of `audio/sfx/README.md`** (free credits ran out) and is in `audio/sfx/<group>/<file_name>.mp3` (two takes `_a`/`_b` for frequent sounds), loudness-normalised; see `audio/sfx/README.md`. ElevenLabs free plan: non-commercial use and attribution required, so regenerate them on a paid plan before any commercial release.

**Sound identity.** Realistic, punchy combat sounds with a 1930s noir jazz layer on top: anything musical (UI, level-ups, stingers, chimes, alerts) is played on jazz instruments (muted trumpet, trombone, upright bass, brushed snare, vibraphone, piano, clarinet, big band brass), and the world is a drowned art deco city at night in the rain. Keep magic warm and lantern-like for the Lamplighter, heavy iron and bells for the Warden, wet and rotten for the dead.

**For Claude Code (Godot port).** Each line is `file_name: prompt (length)`. Hamza sends the files named exactly like this (`.mp3` or `.wav`); convert to `.ogg`, mono for effects / stereo for loops and music, normalise effects to about -16 LUFS short-term and loops to -20. Put them in `assets/audio/sfx/<group>/` and `assets/audio/music/`. Names ending in `_loop` must loop seamlessly (trim to zero crossings, short crossfade). Play 2-3 variants per frequent sound (hits, steps, groans) with +-8% random pitch. Until a file exists, keep the web build's synthesized `SFX` sound for that event (table in `game.js`, `const SFX`). **Tell Hamza which files are still missing whenever audio work comes up.**

## 1. Menus and UI

```
ui_tap: single soft felt piano key tap, muted, warm and dry (0.2s)
ui_back: short low upright bass pluck sliding down a step, dry (0.3s)
ui_confirm: two rising vibraphone notes with a light brushed snare tap, jazz club (0.6s)
ui_toggle: small art deco brass light switch click, metallic (0.2s)
ui_error: muted trombone two short low notes, sad wah-wah (0.6s)
ui_panel_open: velvet curtain swish with a soft cymbal swell (0.6s)
ui_panel_close: velvet curtain swish closing with a soft brushed snare stop (0.5s)
ui_card_flip: playing card flicked onto a felt table, tiny vibraphone ding (0.4s)
ui_card_confirm: bright muted trumpet stab with a rimshot, 1930s big band (0.7s)
ui_page_turn: crisp newspaper page turn (0.5s)
ui_copy_log: typewriter keys clattering then a carriage return bell (0.9s)
title_sting: thunder crack, then a muted trumpet three-note noir motif over upright bass and rain (3s)
menu_ambience_loop: rain on a rooftop at night, distant city, a faint scratchy jazz record from an open window (20s)
host_waiting_loop: old telephone line hum with faint switchboard clicks (6s)
partner_joined: speakeasy door buzzer, then a quick rising vibraphone arpeggio (1.2s)
partner_left: telephone receiver hung up, then one falling muted trumpet note (1.2s)
countdown_tick: wooden metronome tick doubled with a brushed snare (0.2s)
countdown_go: big band brass hit with a cymbal crash (1s)
record_new_best: short swinging brass fanfare with a cymbal choke (1.5s)
```

## 2. Heroes: shared

```
step_wet_roof: boots on a wet tar rooftop, single step, small splash (0.25s)
step_wet_roof_heavy: heavy armoured boot on a wet rooftop, clank and splash (0.3s)
dash: fast cloth and coat whoosh with a splash of water underfoot (0.4s)
hurt_warden: armoured man grunting as he is struck, metal rattle (0.4s)
hurt_lamp: young woman's sharp breath as she is hit, glass lantern rattle (0.4s)
down: hero collapsing onto a wet roof, armour and lantern clatter, then a low muted trumpet note fading (1.5s)
revive: warm rising vibraphone and harp arpeggio with a soft whoosh of light (1.5s)
memory_save: "Not Without You": heartbeat, a glass locket snapping open, a gentle music box melody swelling into warm strings (2.5s)
heal_received: soft warm chime with a gentle breath of air (0.5s)
low_health_loop: slow muffled heartbeat with a faint low cello drone (4s)
level_up: swinging big band brass fanfare, four rising notes, cymbal crash (1.5s)
ability_evolve: big band brass swell into a gong hit, sparkle of vibraphone on top (2.5s)
pickup_xp: tiny bright glass bead clink, like a cocktail glass (0.15s)
pickup_scrap: metal bolts and gears dropping into a tin, short (0.4s)
pickup_rare: coins spilling with a vibraphone glissando (1s)
crit_hit: sharp metallic ping with a short cymbal splash (0.3s)
```

## 3. Warden: Berserker

```
fury_strike_1: fast axe swing whoosh, light, with a metal ring (0.3s)
fury_strike_2: faster axe swing whoosh, slightly heavier (0.3s)
fury_strike_3: big axe swing whoosh and meaty impact, then a short drink-like healing gulp (0.6s)
axe_hit_flesh: axe biting into rotten flesh, wet and heavy (0.3s)
whirlwind_loop: heavy axe spinning fast, continuous whooshing with a metallic hum (3s)
enrage: angry growl rising into a distorted brass stab (1s)
thunder_clap: hands slammed together, huge thunder boom with a shockwave rumble (1.2s)
hurled_axe_throw: axe thrown spinning, rhythmic whoosh (0.5s)
hurled_axe_bounce: axe ricocheting off armour with a clang (0.3s)
ravager_loop: ghostly axe circling, airy spinning whoosh with a faint eerie choir (3s)
bloodthirst: wet blood splash and a spinning axe whoosh with a low demonic hum (0.8s)
phantom_charge: ghostly war horse gallop rushing past with a howling wind (1.2s)
war_banner_plant: heavy pole slammed into a rooftop, cloth snapping in the wind (0.8s)
battle_shout: furious warrior roar with a distorted brass blast behind it (1.5s)
blade_vortex: many blades spinning into a tornado, metallic whirling (1.5s)
carnage: frenzied flurry of axe hits, fast and brutal (1.2s)
wyrm_breath: deep dragon-like roar of fire rushing outward (2s)
thunderlord: lightning bolt strike with crackling electricity and a deep thunder roll (2s)
blood_moon: low ominous drone swelling with a heartbeat and a distant wolf howl (2.5s)
```

## 4. Warden: Executioner

```
headsman_swing: slow heavy greataxe whoosh, deep and weighty (0.6s)
headsman_hit: greataxe chopping through a body, heavy thud (0.4s)
execute: finishing chop, bone crack, then a deep bronze gong toll (1.5s)
iron_skin_form: metal plates locking into place with a ringing shimmer (0.7s)
iron_skin_block: hard clang of steel stopping a blow (0.4s)
iron_skin_strike: metal burst and a ring of blades slicing outward (0.8s)
earthsplitter: stone cracking open in a line, then a rumbling eruption (1.5s)
chain_hook_throw: heavy chain rattling as it flies (0.5s)
chain_hook_yank: chain snapping taut and dragging a body across a wet roof (0.8s)
headsman_throw_charge_loop: low rising hum with crackling heat and a tightening chain creak, building tension (1.2s)
headsman_throw_full: sharp metallic shing and a small burst of flame when fully charged (0.6s)
headsman_throw_release: huge axe hurled, deep spinning whoosh with fire trailing (0.8s)
headsman_throw_impact: massive axe slamming into stone, explosion and lava eruption (2s)
lava_pool_loop: bubbling molten lava with small pops and hiss of steam in the rain (4s)
grand_verdict_lift: heavy axe raised slowly, chains creaking and rising choir (1.5s)
grand_verdict_slam: colossal axe slam, earthquake boom, cathedral bell and choir hit (2.5s)
last_rites: distant funeral bell tolling once with a whispering choir (2s)
death_knell: deep church bell tolling, heavy and final (2.5s)
guillotine: wooden frame creak, steel blade sliding down fast, heavy thunk (1.2s)
hellchains: many iron chains bursting up from the ground, rattling and clanking (1.5s)
deco_spires: stone and brass spires bursting up through a rooftop (1.5s)
ghost_legion: ghostly soldiers marching, armour clinking, hollow war horn (2.5s)
```

## 5. Lamplighter: Healer (light)

```
light_bolt: small bright bolt of light fired, soft zip with a glassy chime (0.3s)
light_bolt_hit: light bolt bursting with a tiny crystal tinkle (0.25s)
prism_split: glass prism refracting, crystal chime splitting into two notes (0.4s)
lighthouse_loop: slow sweeping beam hum with a soft foghorn undertone (4s)
spark_chain: electric sparks jumping between targets, crackling with bright chimes (0.8s)
star_fall: stars whistling down and landing with soft bright impacts (1.5s)
glow_garden: flowers blooming with a gentle shimmer and soft harp notes (1.2s)
halo_pulse: warm pulse of light expanding, deep whoomp with a choir shimmer (1s)
constellation: twinkling stars connecting, glassy celesta notes (1.5s)
aurora: shimmering airy hum with soft choir and wind chimes (2.5s)
rose_window: cathedral stained glass ringing, organ chord swell (2s)
paper_cranes: paper wings fluttering, a flock taking off (1.2s)
starwell: deep magical well of light humming upward, rising celesta (2s)
clockwork_halt: brass clockwork gears grinding to a stop, ticking freezes, glass bell (2s)
sun_kite: kite string humming in the wind, warm rising tone (1.5s)
```

## 6. Lamplighter: Firebrand (fire)

```
cinder_lob: burning cinder thrown, small whoosh of flame (0.4s)
cinder_splash: cinder bursting into flames, crackling splash (0.5s)
fireflies_loop: buzzing embers circling, soft crackle and tiny chimes (3s)
ember_moths: fluttering wings made of fire, crackle and whoosh (1s)
paper_lanterns_release: paper lanterns rising with a soft rustle (0.8s)
paper_lanterns_burst: paper lantern dropping and bursting into flame (0.6s)
candle_wards: candles igniting one by one with soft pops and a warm hum (1.2s)
fire_fox: fox-like fiery spirit dashing, crackling flame whoosh with a small yip (1s)
firewall: wall of flames roaring up and crackling (1.5s)
pyre: large bonfire igniting with a deep whoomp (1.5s)
phoenix: fiery bird screech with roaring flames and wingbeats (2s)
grand_finale: fireworks launching and bursting with big band brass hit (3s)
burning_enemy_loop: flesh burning, crackling fire and sizzle (3s)
spark_meter_full: short bright vibraphone run and a match strike (0.8s)
```

## 7. The dead (enemies)

```
shadow_groan: rotting zombie low groan, wet and raspy (1.2s)
shadow_attack: zombie lunging with a snarl and a wet claw swipe (0.6s)
shadow_death: zombie collapsing into a wet splatter with a dying gurgle (0.8s)
zombie_death_burst: body bursting into dark ash and goo, short (0.5s)
brute_groan: huge zombie bellowing, deep and guttural (1.5s)
brute_slam: massive fists slamming a rooftop, heavy thud and debris (1s)
brute_death: giant body crashing down, heavy thud and long groan (1.5s)
gunman_burst: 1920s tommy gun short burst, slightly muffled by rain (0.8s)
gunman_reload: tommy gun drum magazine clicked in (0.6s)
bomber_fuse_loop: lit fuse fizzing with a faint ticking (2s)
bomber_explode: bomb exploding on a rooftop, debris and glass (1.5s)
elite_roar: armoured zombie champion roaring, metal rattling (1.5s)
horde_ambience_loop: many distant zombies groaning and shuffling in the rain (15s)
zombie_climb: zombie clawing over a roof ledge, scraping and grunting (1s)
enemy_spawn: dark portal rasp with a low swell, short (0.8s)
enemy_projectile_hit: bullet striking a hero's armour, metallic spark (0.3s)
```

## 8. Boss

```
boss_warning: air raid siren played by a muted trumpet section, ominous, with a low drum roll (3s)
boss_roar: monstrous roar echoing between skyscrapers, thunder underneath (2.5s)
boss_slam: colossal impact shaking a rooftop, stone breaking (1.5s)
boss_charge: huge creature charging, heavy footsteps accelerating (1.5s)
boss_phase_change: distorted brass blast, glass shattering, roar (2s)
boss_death: enormous creature collapsing with a long dying roar, then silence and rain (4s)
```

## 9. Run events

```
night_start: thunder rolls, a jazz drummer counts in on the hi-hat, brass stab (2.5s)
wave_incoming: low drum roll building with a tense muted trumpet note (2s)
divide_warning: fire bell clanging fast, crackling flames (2s)
divide_bridges_ignite: bridges catching fire, roaring flames and creaking wood (2.5s)
divide_bridge_collapse: burning wooden bridge collapsing into water, splash and hiss (2.5s)
divide_reunion: warm brass and strings swell, hopeful (2s)
dawn_victory: rooster far away, then a triumphant swinging big band brass fanfare (4s)
game_over: lone muted trumpet playing a slow falling phrase in the rain (3s)
pause: record scratch slowing to a stop (0.6s)
unpause: record spinning back up to speed (0.6s)
```

## 10. Environment (levels)

```
rain_loop: steady rain on a tar rooftop and puddles, city at night (20s)
rain_heavy_loop: heavy downpour, gutters overflowing (20s)
storm_thunder: close lightning crack followed by rolling thunder (4s)
wind_loop: cold wind gusting around skyscrapers, low howl (15s)
blizzard_loop: howling blizzard wind with snow hiss, gusts rising and falling (20s)
water_lapping_loop: water lapping against stone walls of a flooded building (15s)
water_splash: object splashing into deep water (0.8s)
water_geyser: burst of water shooting up then raining down (2s)
wave_crash: wave crashing against a stone wall (1.5s)
whirlpool_loop: swirling water draining, gurgling (6s)
neon_sign_buzz_loop: old neon sign buzzing and flickering (6s)
lamp_flicker: gas street lamp sputtering (1s)
lantern_swing_loop: metal lantern creaking on a hook in the wind (5s)
tesla_coil_loop: tesla coil humming with sharp electric crackles (5s)
power_line_arc: downed power line arcing and spitting sparks in a puddle (2s)
gas_leak_loop: hissing gas leak from a rooftop vent (5s)
toxic_puddle_loop: thick bubbling toxic sludge (5s)
lightning_strike: lightning striking a rooftop, blinding crack and sizzle (2s)
barrel_explosion: explosive barrel blowing up, fireball and flying debris (2s)
fire_crackle_loop: wooden debris burning, crackling and popping (6s)
brazier_loop: iron brazier fire crackling softly (6s)
fountain_loop: small stone fountain splashing gently (6s)
force_field_loop: glassy electric shield humming (5s)
force_field_hit: bullet striking an energy shield, glassy ripple (0.5s)
hatch_open: rusty roof hatch creaking open, then clawing hands and a groan below (2s)
smoke_bomb: canister clinking down and hissing out thick smoke (2s)
pigeons_takeoff: flock of pigeons bursting into flight from a ledge (1.5s)
bats_flyby: bats squeaking and fluttering past (1.5s)
chest_open: heavy wooden chest lid kicked open, coins spilling, short jazz brass hit (2.5s)
key_glint: tiny magical glint, bright bell (0.5s)
tree_creak: old tree trunk creaking under strong wind (1.5s)
branch_snap: branch snapping in the wind (0.6s)
transition_blinds: venetian blinds snapping shut (0.6s)
transition_crt: old television switching off with a high whine and thump (1s)
transition_burn: paper film burning with a fiery whoosh (1.5s)
transition_dissolve: glassy granular shimmer dissolving (1.2s)
```

## 11. Base mode

```
build_place: heavy plank set down and hammered three times (1s)
build_complete: construction finished, final hammer hit and a short swinging brass flourish (1.5s)
repair_loop: hammering and sawing wood (3s)
barricade_hit: zombie fists pounding a wooden barricade (0.6s)
barricade_break: wooden barricade splintering and collapsing (1.2s)
turret_fire: mounted gun firing a short burst (0.6s)
generator_loop: old diesel generator chugging (6s)
generator_fail: generator sputtering and dying (2s)
scrap_deposit: armful of scrap metal dumped onto a pile (1s)
craft_item: workbench crafting, tools clinking, then a bright vibraphone ding (1.5s)
raid_alarm: old air raid siren winding up over the city (4s)
camp_ambience_loop: quiet rooftop camp at night: brazier crackle, distant rain, faint gramophone jazz (20s)
```

## 12. Team combos (duo abilities, the biggest co-op moments)

```
combo_lit_steel: axe blade igniting with a whoosh of lantern fire and a ringing metal shing (1.5s)
combo_kindred_flames: two fires roaring together into one big blaze with a warm brass swell (2s)
combo_witness: deep cathedral bell and a held choir chord, solemn and bright (2.5s)
combo_lantern_ward: glass lantern shield humming up around two people, warm chime and soft whoosh (1.5s)
combo_bond_of_light: two rising vibraphone arpeggios meeting in one bright chord, warm and tender (2s)
combo_ember_storm: swirling storm of embers, roaring wind and crackling fire (2.5s)
combo_lightning_rod: axe raised to the sky, lightning bolt striking it, huge electric crack and thunder (2s)
combo_prismatic_axe: spinning axe ringing through glass, crystal prism shimmer and metal whoosh (1.5s)
combo_sanctuary: dome of light sealing shut with a deep organ chord and choir (2.5s)
combo_blood_phoenix: firebird screech with a heartbeat and a roaring blaze rising (2.5s)
combo_hellfire: ground splitting open, fire erupting with a deep demonic roar (2.5s)
combo_verdict_of_light: huge axe slam and a blinding burst of light, gong and choir hit (2.5s)
combo_doom_clock: giant clock ticking slowly, then a deep bell tolling midnight with a brass blast (3s)
combo_ready: short swinging brass call and cymbal swell, two instruments in harmony (1.2s)
```

## 13. Meters, status and feedback

```
rage_full: angry growl into a distorted trumpet stab, short (0.8s)
blood_boil_stack: thick heartbeat thump with a wet pulse (0.4s)
blood_boil_max: racing heartbeat into a deep boom and a low brass hit (1.2s)
ability_ready: single bright vibraphone ping with a soft rimshot (0.4s)
enemy_stunned: dizzy cartoon-free metallic ring, short wobble (0.6s)
enemy_slowed: thick muffled whoosh slowing down, low pitch drop (0.6s)
enemy_ignite: small burst of flame catching on cloth (0.5s)
execute_mark: short eerie bell ding with a whisper (0.6s)
revive_progress_loop: warm rising hum with gentle heartbeat and soft chimes (3s)
last_minute_warning: clock tower chime and a tense muted trumpet note (2s)
memory_spent: glass locket closing with a soft sigh and a fading music box note (1.5s)
```

## 14. More of the dead

```
runner_screech: fast zombie screeching as it sprints, raspy (0.8s)
runner_steps_loop: fast wet footsteps of a sprinting zombie on a rooftop (2s)
bloater_swell: bloated zombie body swelling and gurgling, stretching skin (1.2s)
bloater_burst: bloated body bursting in a wet gassy splatter (1s)
zombie_dog_growl: undead dog growling, wet and rasping (1s)
zombie_dog_bark: undead dog barking twice, hoarse (0.8s)
tophat_zombie_cackle: undead gentleman wheezing a dry cackle (1.2s)
riot_zombie_shield: riot shield banging, zombie groan behind it (0.8s)
rotking_roar: enormous rotting monster roaring, wet and echoing (2.5s)
rotking_slam: colossal rotten fists slamming concrete, debris (1.5s)
rotking_death: giant rotting body collapsing, long gurgling groan (3.5s)
```

## 15. Water

```
wade_step: boot stepping through ankle-deep water, splash (0.4s)
fall_in_water: person falling into deep water, big splash and bubbles (1.5s)
climb_out_water: person climbing out of water onto stone, dripping (1.2s)
```

## 16. Base mode extras and connection

```
gate_open: heavy steel gate grinding open on rusty rails (1.5s)
gate_close: heavy steel gate slamming shut with a metal clang (1.2s)
floodlight_on: large floodlight switching on with a heavy clunk and electric hum (1s)
spikes_hit: zombie impaled on wooden spikes, wet crunch (0.6s)
infirmary_heal: soft medical chime and a calm exhale (1s)
radio_mast_loop: old radio static crackling with faint distant voices (6s)
generator_damaged_alarm: generator coughing with a ringing alarm bell (2s)
connection_lost: old telephone line going dead, dial tone hum then click (1.5s)
reconnecting_loop: telephone switchboard clicks and soft static (3s)
join_failed: busy signal tone, three beeps (1.2s)
skills_open: leather book opening and pages fanning (0.6s)
card_hover: soft paper slide with a tiny chime (0.25s)
```

## 17. Music (Suno or Udio; style in the style field, description below it, instrumental)

```
title_theme
Noir art deco jazz, 1930s big band meets dark synthwave, muted trumpet lead, upright bass, brushed drums, rain ambience, melancholic and grand, 85 BPM, instrumental
A haunting main theme for a co-op game set on the rooftops of a drowned art deco city at night. Muted trumpet carries a memorable melody over walking upright bass and soft piano chords, low analog synth pads underneath, distant thunder. Starts intimate, swells into a brass chorus, ends quiet. Loopable.
```

```
run_loop
Dark electro swing, driving noir jazz, punchy drums, staccato brass stabs, slap upright bass, gritty synth bass, tense and relentless, 128 BPM, instrumental, seamless loop
Combat music for a survivors-like game: two heroes fighting endless zombie hordes across rain-soaked art deco rooftops. Constant forward drive, swung hi-hats, brass hits on the downbeat, a sly clarinet motif, rising tension without a big climax so it can loop for minutes.
```

```
run_late_loop
Aggressive dark electro swing, heavy industrial drums, distorted brass, fast walking bass, choir pads, urgent and chaotic, 140 BPM, instrumental, seamless loop
The final minutes of the night: the horde at its worst, everything on fire. Same noir jazz DNA but heavier and faster, pounding toms, screaming trumpet lines, dark choir, no breaks. Loopable.
```

```
divide
Tense noir underscore, sparse piano, ticking percussion, low cello drones, distant muted trumpet, crackling fire ambience, anxious and lonely, 100 BPM, instrumental
The bridges between rooftops burn and two partners are separated, each fighting alone for 35 seconds. Thin, anxious arrangement: an isolated piano figure, a heartbeat kick, the trumpet melody far away as if calling across the gap. Builds slowly toward a reunion swell at the end.
```

```
boss
Epic dark big band, thunderous timpani, blaring brass section, pipe organ, distorted synth bass, menacing tango rhythm, 110 BPM, instrumental, loopable
Boss fight on an art deco skyscraper rooftop during a lightning storm. A menacing tango-noir groove, full brass section trading blows with a church organ, timpani rolls, sudden stops for dramatic hits. Theatrical and dangerous.
```

```
base_camp
Calm noir lounge jazz, warm Rhodes piano, soft brushed drums, upright bass, gentle saxophone, crackling vinyl, rain on windows, 72 BPM, instrumental, loopable
A safe rooftop camp between zombie raids: braziers burning, a fountain trickling, two survivors resting. Warm, late-night speakeasy mood, slightly bittersweet. Loopable.
```

```
dawn
Triumphant art deco orchestral jazz, soaring trumpet, warm strings, swelling brass, sunrise, hopeful and emotional, 90 BPM, instrumental, 45 seconds
The sun rises over the flooded city after surviving the night together. The main theme's trumpet melody returns in a major key, carried by strings and full brass, then settles into a gentle piano ending.
```

```
game_over
Somber noir jazz, solo muted trumpet, sparse piano, rain, slow and mournful, 60 BPM, instrumental, 30 seconds
Defeat on a dark rooftop in the rain. A lone muted trumpet plays the main theme slowly and broken, a few piano notes, fading into rain and distant thunder.
```
