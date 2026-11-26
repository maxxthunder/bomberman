# Bomberman Hero (Nintendo 64, 1998): secrets

Hudson's 3D platformer: Bomberman Hero: Mirian Oujo o Sukue! in Japan. Everything here comes from the three ROMs and
from BizHawk (Mupen64Plus core). Addresses are N64 RAM addresses on the US ROM unless a region is named; "written"
means a value put into RAM in the emulator.

Prior art: the GameFAQs "Bomberman Hero" cheats page and a second page on the game's debug material (both in `res/`: the Options unlocks, the hidden
planet and the Start presses for the bonus stages; the debug-flag code with its action menu and in-game menu, and the
checkerboard test maps). Marks: ★ **New** (in neither), **Known**.

![Title screen](img/hero/title.png) ![Title screen (Japan)](img/hero/title_jp.png)

| Dump | Game code | Debug menu tag |
|---|---|---|
| Bomberman Hero - Mirian Oujo o Sukue! (Japan).z64 | NBDJ | `DBG---1998/03/15-A` |
| Bomberman Hero (USA).z64 | NBDE | `MASTER ----- DEBUG` |
| Bomberman Hero (Europe).z64 | NBDP | `MASTER ----- DEBUG` |

## No passwords: the save

Four files on the cartridge's EEPROM, `78`-byte records with a `BOMHERO` magic. Nothing is written to a Controller Pak.

## ★ The debug flag

One byte, `8016E424` (Japan `8016E41B`), switches on two debug menus. The game clears it at start-up, and no
instruction in any of the three ROMs can turn it from 0 to non-zero: the only stores of 1 run when it is already 1 or
2. A write trap from power-on through the logos, title, file select, a new game, a stage, Game Over and Continue saw
no write (US ROM), and seven button sets held at power-on left it at 0. So the menus need a cheat device:
**`8016E424 0001`** (Japan **`8016E41B 0001`**). Held from the first frame, the game boots normally.

A second trap run with a save file covered Score, Options, the Sound Test, Copy, Clear, the Planet 6 boss and three
ending scenes; on the European and Japanese ROMs it ran from power-on to the first stage. The credits (scene `BB`,
all 83 lines, 9,600 frames) and scene `BA` ran with no write to it, reached by warp. Not covered: an ending reached
by play. ![The credits' last line, and the result screen after them](img/hero/credits_trap.png) The logo
and title programs were read in full; the other menus were read at their button tests, which are A, B, Start and
directions only, apart from C-Left, C-Right and C-Down on the Options Sound Test. The first boot screen does carry
a Start code, but it sets the Bonus entry below, not this flag.

### [BOMBERMAN ACTION MENU]: Z + Start in a stage

![US](img/hero/gs_debug.png) ![Japan](img/hero/gs_debug_jp.png)

| Line | What it does | |
|---|---|---|
| GAME START 0-7 | restarts with a ready-made save in file 4: 1-4 Planets 2-5, 5 Garaden map 7 of 7, 6 Gossick with everything, 7 Garaden with 23 of 24; 0 a normal boot | ![Action menu: GAME START 1-7: the file select after GAME START 6, and its boss stage](img/hero/game_start.png) |
| MAP NUMBER 00-BF | loads that map | ![Map B3](img/hero/map_b3.png) |
| MAP TEST | loads the map without its collision and floor data: HUD on black | |
| CAMERA TYPE 0-10 | the camera number: 2 the map's own, 4 close from the far side, 6 high side view, 7 low from outside | ![4 and 6](img/hero/camera.png) |
| TITLE TEST | an empty case | |
| ENTRY EDIT | an object editor; its SAVE MODE prints to a routine that is empty in the released game | ![An object-placement editor running on the chosen map](img/hero/entry_edit.png) |
| MUSIC NUMBER, SOUND NUMBER | play 0-100 hex | |
| DEMO 0-9 | cutscenes | ![1 and 2](img/hero/demo.png) |
| SHOCK TEST | Rumble Pak test | ![A Rumble Pak test: TOTAL TIME, ON TIME, OFF TIME](img/hero/shock_test.png) |

### The in-game menu: pause, then L

![(MAIN MENU): TIMER BAR, DEBUG DISPLAY MODE, NO DAMAGE, NO ATTRIBUTE, G BUTTON DEBUG, BOM, FIRE, DISPTYPE](img/hero/ingame_menu.png) ![LIGHT EDIT and FOG EDIT](img/hero/light_fog.png)

| Line | Address | Effect |
|---|---|---|
| TIMER BAR | `8016E3E4` | a frame-time bar ![A frame-time bar with three counters along the bottom of the screen](img/hero/timer_bar.png) |
| DEBUG DISPLAY MODE | `8016E3F7` | 1 position and STAGE/AREA/MAP/CLEAR, 2 player and camera ![In-game debug menu: DEBUG DISPLAY MODE: mode 1 with the timer bar, and mode 2](img/hero/display_modes.png) |
| NO DAMAGE | `8016E3FC` (Japan `8016E404`) | no damage; works without the debug flag ![Enemy contact without and with](img/hero/no_damage_enemy.png) |
| NO ATTRIBUTE | `8016E404` (Japan `8016E406`) | floor types stop working: exits, currents and lifts; spikes and hot plates still hurt ![Floor types stop working: an exit floor no longer ends the stage](img/hero/no_attribute.png) ![Spikes, off and on](img/hero/no_attribute_spikes.png) |
| G BUTTON DEBUG | `8016E40C` | hold Z to fly, A up, B down; Z + L ends the map; works without the debug flag ![G BUTTON DEBUG](img/hero/g_button.png) |
| BOM, FIRE | `8016523F`, `80165240` | extra bombs and fire, 0-3; fire scales the blast 0.60-1.50 ![Fire 0 and 3](img/hero/fire_byte.png) |
| DISPTYPE | `80177974` | what is drawn in the distance on some maps ![Map 2B at 0 and 3](img/hero/disptype.png) |

## GameShark codes

Held RAM writes in BizHawk, written in GameShark form; none was run on a GameShark.

| Code | US and Europe | Japan | |
|---|---|---|---|
| Debug mode | `8016E424 0001` | `8016E41B 0001` | |
| 4 bombs | `8016523F 0003` | `80165239 0003` | ![Before and with bombs, fire, gems and health held](img/hero/gs_stats.png) |
| Fire 3 | `80165240 0002` | `8016523A 0002` | ![Japan](img/hero/gs_stats_jp.png) |
| 50 gems | `80165241 0032` | `8016523B 0032` | |
| Health 2 bars | `80165244 0002` | `8016523E 0002` | |
| 7 lives | `80165243 0007` | `8016523D 0007` | ![7 lives](img/hero/gs_lives.png) ![7 lives](img/hero/gs_lives_jp.png) |
| No damage | `8016E3FC 0001` | `8016E404 0001` | ![Fall penalty without and with](img/hero/gs_no_damage.png) ![No damage](img/hero/gs_no_damage_jp.png) |
| Fly with Z | `8016E40C 0001` | `8016E40C 0001` | ![Hold Z to fly: A rises, B sinks, the stick moves; Z + L ends the map](img/hero/gs_fly.png) |

No damage held against the fall penalty on all three ROMs, and against enemy contact and two bosses on the US ROM.
The map number (`8016E428`, Japan `8016E420`) is read only when a
map loads, so there is no one-line warp; MAP NUMBER in the action menu is the warp.

## ★ Unlocks

- **Planet 6, Gossick.** Save flag bit 1 (record `+44`) is set at a stage clear when all 24 collectible bits are held
  and every stage of Planets 1-5 has a score of 5. With it, and Garaden cleared, the planet select and the Score
  screen show six planets. ![Without and with the flag](img/hero/gossick.png) ![With it, and Garaden cleared, the planet select and the Score screen show six planets](img/hero/score_planets.png)
  On the US ROM the game set the flag itself: on a file one stage short, that stage was finished with a score of 5
  (finish and score forced), the flags byte went `05` → `07` by the game's own store, a scene of the planets played
  with no text, and Gossick was there after a power cycle. With a low score the flag stayed off.
  ![The tally, the scene, and after a power cycle](img/hero/gossick_earned.png)
  Gossick's third stage is listed as Vs.???? even once cleared. ![Gossick's third stage is listed as Vs.???? even once cleared](img/hero/vs_unknown.png)
- **Options.** Slider Race needs three planets with every stage at 5, Golden Bomber five, Millian's Treasure Hunt all
  six. The game calls such a planet Bomber Hero · Gold (`800697F0` sums the stage ranks against a table at US ROM
  `0FE120`; the top step is five times the stage count). ![The game calls such a planet Bomber Hero · Gold (800697F0 sums the stage ranks against a table at US ROM 0FE120; the top step is five times…](img/hero/gold_medal.png) Any five count for Golden
  Bomber: Gossick is the sixth planet and nothing tests its clear on its own. Shown by writing scores: three gold
  planets plus a gold Gossick give no Golden Bomber, four plus a gold Gossick do.
  ![Three gold planets and a gold Gossick, and four and a gold Gossick](img/hero/options_gossick.png)
  In Japan the Treasure Hunt opens once Gossick's three stages are cleared at any rank, even with four gold planets.
  ![Japan: five gold planets and no Gossick, and four with Gossick](img/hero/options_jp_rule.png) ![Four planets, and six](img/hero/options.png) ![Two, three and five](img/hero/options_2_3_5.png)
  - Slider Race: a timed race against a rival on the Bomber Slider. ![A timed one-on-one Bomber Slider race against a rival](img/hero/slider_race.png)
  - Golden Bomber: three scored stages as a gold Bomberman (maps `6F`, `70`, `65`). ![A gold Bomberman plays three scored stages of his own](img/hero/golden_bomber.png)
  - Millian's Treasure Hunt: the planets again, looking for 24 treasures. ![The planets are replayed to find 24 treasures](img/hero/treasure_hunt.png)
    The treasures are 24 bits of the save record (`+48`-`+4A`). When the set becomes complete during a Treasure Hunt
    stage the game plays map `B0`, a celebration at Millian's castle, and returns to Options; no flag is set. Shown
    by writing the three bytes in a stage and forcing the finish. ![Treasure Hunt: find all 24 treasures: the pause screen at 8/8 three times, and the scene](img/hero/treasure_all.png)
  - Slider Race and Golden Bomber wrote nothing to the save file in the runs made. The text has one time line,
    "Your time is", and no best-time or score-table wording.
  - In the Sound Test, holding C-Left or C-Right turns the band, and C-Down turns it back. ![In the Sound Test, holding C-Left or C-Right turns the band, and C-Down turns it back](img/hero/sound_test.png)
- Holding B throws more bombs at once: one after a 20-frame hold, two after 150, four after 300, whatever the bombs
  byte holds.
- Flag bits 0 and 2 are set when Garaden and Gossick are cleared; nothing was found that reads them.

## ★ Unused maps

35 of the 192 maps have nothing pointing to them: not the stage-select table (`80106DA0`), any map's exit list or any
map number in the code. Loaded with MAP NUMBER on the US ROM.

- `71`-`7C`, `7E`: checkerboard test rooms. ![71, 7B, 7C and 7E](img/hero/test_rooms.png)
- `BC`-`BF` and `6D`. ![A blue-brick room with a red curtain wall, four times over, and a starfield with no floor](img/hero/maps_bc_6d.png)
- `01 07 14 1A 20 24 2C 34 3A 3F 48 4B 56 5B 60`: one spare room beside each group of stages.
  ![01, 2C, 4B and 60](img/hero/spare_rooms.png)
- `26` and `7D`, both tagged as stage 3-1-1. ![An alternate first room for Planet 3's first stage, and a Bomber Copter scene in the same canyon](img/hero/maps_26_7d.png)

Not ruled out: a map number stored through a computed pointer, or an exit index past the end of a list.

The full table. Columns: map, stage-area-map from its record (`*` = clear flag 0), how it is reached, exit list.
`S` both stage-select bytes, `S0` first only, `S1` alternate only, `K` a constant in code, `x` only through another
map's exit, `--` nothing.

```
00 1-1-1* S0 80,00                   40 4-2-1  S1 41,00                   80 1-1-1* x  88,00
01 0-0-0  -- 7F,00                   41 4-2-2  S  4A,00                   81 1-1-5* x  82,00
02 1-1-1  S1 03,00                   42 4-2-5  S  92,00                   82 1-1-5  x  09,00
03 1-1-2  S  04,06,03,03             43 4-2-4  S  42,5F                   83 1-2-7* S0 0F,00
04 1-1-4  S  05,00                   44 4-3-2* S0 45,45,45,45             84 1-2-7  x  10,00
05 1-1-5* S  81,00                   45 4-3-2  S1 69,00                   85 2-2-1* S0 1C,00
06 1-1-3  S  05,06                   46 4-3-3  S1 6A,00                   86 2-2-6* S0 57,00
07 0-0-0  -- 7F,00                   47 4-3-4* S1 6B,00                   87 2-2-6* x  90,00
08 3-1-5  S  94,00                   48 0-0-0  -- 7F,00                   88 1-1-1* x  02,00
09 1-2-1  S  0A,00                   49 5-2-2  S  54,00                   89 3-2-7* S0 58,00
0A 1-2-2  S  0B,00                   4A 4-2-3  S  43,00                   8A 1-3-4* S0 13,00
0B 1-2-3  S  0D,0C                   4B 0-0-0  -- 7F,00                   8B 3-2-7  x  35,00
0C 1-2-5  S  0E,00                   4C 5-1-1  S1 4D,00                   8C 1-3-4  x  A6,00
0D 1-2-4  S  0E,00                   4D 5-1-2  S  4E,00                   8D 3-3-5  x  9B,00
0E 1-2-6  S  83,00                   4E 5-1-3  S  9D,00                   8E 3-2-1* x  2D,00
0F 1-2-7* S1 84,00                   4F 5-1-4* S1 9E,A7                   8F 2-3-4  x  98,00
10 1-3-1  S  11,00                   50 5-1-5  S  51,00                   90 2-2-6  x  21,00
11 1-3-2  S  12,00                   51 5-1-6  S  9F,00                   91 2-3-4* S0 25,00
12 1-3-3  S  8A,00                   52 5-1-7* S1 A0,00                   92 4-3-1* S0 59,00
13 1-3-4* S1 8C,00                   53 5-1-7* x  A2,00                   93 4-3-5  x  9C,00
14 0-0-0  -- 7F,00                   54 5-2-3* S  B8,00                   94 3-2-1* S0 8E,00
15 2-1-1  S1 16,15,15,A8             55 6-1-3  S1 55,00                   95 3-3-5* S0 39,00
16 2-1-2  S  17,16,16,16             56 0-0-0  -- 7F,00                   96 4-2-1* S0 40,00
17 2-1-3* S  5D,5E,17,17,17,00       57 2-2-6* S1 87,00                   97 4-3-5* S0 5A,00
18 2-1-4  S  85,18,18,00             58 3-2-7* S1 8B,00                   98 3-1-1* S0 27,00
19 2-1-5  S  85,00                   59 4-3-1* S1 9A,00                   99 3-2-5  x  A9,00
1A 0-0-0  -- 7F,00                   5A 4-3-5* S1 93,00                   9A 4-3-1  x  44,00
1B 2-2-2  S  1F,1E                   5B 0-0-0  -- 7F,00                   9B 4-1-1* S0 3D,00
1C 2-2-1  S1 1C,1B                   5C 3-2-6* x  33,00                   9C 5-1-1* S0 A5,00
1D 2-2-5  S  86,00                   5D 2-1-3  x  18,00                   9D 5-1-4* S0 4F,00
1E 2-2-4  S  1D,1E,1E,1E,1E,1E,1E,1E,1E,00   5E 2-1-3  x  19,00                   9E 5-1-4  x  50,00
1F 2-2-3  S  1D,00                   5F 4-2-4* x  43,00                   9F 5-1-7* S0 52,00
20 0-0-0  -- 7F,00                   60 0-0-0  -- 7F,00                   A0 5-1-7* x  6C,00
21 2-3-1  S  22,00                   61 0-0-0  K  7F,00                   A1 5-1-7* x  53,00
22 2-3-2  S  23,00                   62 0-0-0  K  7F,00                   A2 5-1-7  x  A3,00
23 2-3-3  S  91,00                   63 0-0-0  K  7F,00                   A3 6-1-1* S0 66,00
24 0-0-0  -- 7F,00                   64 0-0-0  K  7F,00                   A4 6-1-3* S0 55,00
25 2-3-4* S1 8F,00                   65 6-3-3* S  B3,00                   A5 5-1-1* x  4C,00
26 3-1-1* -- 27,00                   66 6-1-1  S1 67,00                   A6 2-1-1* S0 15,00
27 3-1-1  S1 28,00                   67 6-1-2  S  A4,00                   A7 5-1-4  x  50,00
28 3-1-2  S  29,00                   68 2-1-1  x  16,68,68,00             A8 2-1-1* x  68,00
29 3-1-3  S  2A,08                   69 4-3-3* S0 46,46,46,46             A9 3-2-6* S0 33,00
2A 3-1-4  S  94,00                   6A 4-3-4* S0 47,47,47,47             AA 1-1-7* K  7F,00
2B 5-2-1  S1 49,00                   6B 4-3-4  x  97,97,97,97             AB 1-1-1  K  7F,00
2C 0-0-0  -- 7F,00                   6C 5-1-7* x  A1,00                   AC 6-2-1* S  6E,00
2D 3-2-1  S1 30,2F,2D,2D             6D 0-0-0  -- 7F,00                   AD 6-2-1  K  7F,00
2E 3-2-2* x  30,00                   6E 6-2-1* x  AD,00                   AE 6-2-1  K  7F,00
2F 3-2-3  S  31,00                   6F 6-3-1  S1 70,00                   AF 0-0-0  K  7F,00
30 3-2-2  S  31,2E                   70 6-3-2  S  65,00                   B0 0-0-0  K  7F,00
31 3-2-4  S  32,32                   71 0-0-0  -- 7F,00                   B1 6-3-1* S0 B2,00
32 3-2-5* S  99,00                   72 0-0-0  -- 7F,00                   B2 6-3-1* x  6F,00
33 3-2-6  S1 89,5C                   73 0-0-0  -- 7F,00                   B3 6-3-3* x  B4,00
34 0-0-0  -- 7F,00                   74 0-0-0  -- 7F,00                   B4 6-3-3  x  7F,00
35 3-3-1  S  36,35,35,35,35,35,35,35,35,35,35,00   75 0-0-0  -- 7F,00                   B5 5-2-1* S0 B6,00
36 3-3-2  S  37,00                   76 0-0-0  -- 7F,00                   B6 5-2-1* x  B7,00
37 3-3-3  S  38,00                   77 0-0-0  -- 7F,00                   B7 5-2-1* x  2B,00
38 3-3-4  S  95,00                   78 0-0-0  -- 7F,00                   B8 5-2-3* x  B9,00
39 3-3-5* S1 8D,00                   79 0-0-0  -- 7F,00                   B9 5-2-3  x  7F,00
3A 0-0-0  -- 7F,00                   7A 0-0-0  -- 7F,00                   BA 0-0-0  K  7F,00
3B 4-1-3  S  96,3B                   7B 0-0-0  -- 7F,00                   BB 0-0-0  K  7F,00
3C 4-1-2  S  3B,3E                   7C 0-0-0  -- 7F,00                   BC 0-0-0  -- 7F,00
3D 4-1-1  S1 3C,00                   7D 3-1-1  -- 7F,00                   BD 0-0-0  -- 7F,00
3E 4-1-4  S  96,00                   7E 0-0-0  -- 7F,00                   BE 0-0-0  -- 7F,00
3F 0-0-0  -- 7F,00                   7F 6-3-7  filler 7F,00               BF 0-0-0  -- 7F,00
```

## ★ The Bonus code

On the first screen after power-on, 10 to 14 presses of Start inside 60 frames, with no gap of 7 frames or more, set
the gate byte `801776F8` (Japan `80177720`). The counter is in the controller code (`8001DCEC`) and runs only during
that first screen; the byte is cleared once at power-on and set nowhere else. With it the file select draws a
seventh entry, Bonus (Japan: おまけ), under Stereo, and Up from Select lands on it.

Played with the pad alone on all three ROMs, debug flag off and nothing written: 12 presses, one every 5 frames, set
the gate; the entry appeared, on the US ROM also with four empty files; A on it set mode byte `80177630` = 4 and
loaded map `B5`. The bounds of 10 to 14, the gap and the window are read from the code; only the 12-press rhythm was
played. The screen is the licence screen in the US and Europe and the HUDSON logo in Japan. Twelve presses during the
intro movie that follows did nothing. ![The US licence screen](img/hero/bonus_code_screen_us.png)
![Bonus selected, and the briefing](img/hero/bonus_code.png) ![Europe and Japan](img/hero/bonus_code_eu_jp.png)
![The screens the presses go on, Europe and Japan](img/hero/bonus_code_screens.png)

The mission, on the US ROM: `B5` the briefing, `B6` the Bomber Jet takes off, `B7` it flies to a planet, the stages
`2B`, `49` and `54` each with a Clear Points tally, `B8` the jet flying home, `B9` the landing with a Total Score
box, then the file select with the cursor back on Bonus. The three stages were ended with the debug finish, not
played. ![White bomb mission](img/hero/white_bomb_mission.png) ![White bomb scenes](img/hero/white_bomb_scenes.png)
![Maps 49 and 54](img/hero/bonus_stages.png) ![The landing and the Total Score](img/hero/bonus_end.png)

- Mode 4 takes the same branches as Slider Race and Golden Bomber: no planet or stage select, no rank stored and no
  save after a stage, Bomberman stays white. The save records of two files were compared at every step of the
  mission and no byte changed. The pause screen has lives and Continue / Quit only.
- Maps `2B`, `49` and `54` are tagged 5-2-1 to 5-2-3, an area with no area picture and no stage-name labels.
- The briefing in Japan reads "Good work, White Bomber! Here is your next mission. Destroy the enemy's secret base
  on Planet Bonbori!" The US and European line, "The secret in Bomber Star will be destroyed!", turns it round.
  ![Destroy the enemy's secret base on Planet Bonbori!" The US and European line, "The secret in Bomber Star will be destroyed!", turns it round](img/hero/bonus_briefing_jp.png)
- Addresses: cursor `80333424` (Japan `803333E4`), mode byte `80177630` (Japan `8017761C`). Writing the cursor to 6
  on the file select and pressing A reaches the mission without the code.

## ★ BACKUP MEMORY TEST

A developer screen with no caller anywhere (`80020550`, `80020844`). Run by writing the two scene callbacks
(`8016526C`, `80165274`). It shows each port's Controller Pak status and a note list, and offers PAK DATA WRITE,
PAK DATA READ, EEPROM DATA WRITE and EEPROM DATA READ. EEPROM DATA WRITE fills the first `200` bytes of the save
memory with a test pattern and so erases all four files. ![A developer test of the Controller Pak and the cartridge's save memory that nothing in the game calls](img/hero/backup_test.png)

## Other leftovers

- 652 `NAME_` object labels (US ROM `1172F8`), printed only by ENTRY EDIT. 304 of those objects are placed by no map
  (30 blank slots, 274 named). The US ROM's code creates 257 of the named ones (creator `80027464`, 697 call sites,
  plus `80027C00`, direct id stores and the item spawner `800941C4`); the callers were not traced to live code.
  Nothing creates the other 17:

  | Id | Name | |
  |---|---|---|
  | 57-63 | ITMDUMMY9-15 | spare item slots sharing the bomb item's graphics |
  | 67 | SOFTBLK3 | a blue X crate ![Placed by hand in test map 7B](img/hero/unused_object.png) |
  | 72, 73 | CRASH2, CRASH3 | no graphics |
  | 247, 343 | GAGON_F, NGOGL_IC | no graphics; their sibling parts are created |
  | 421, 426, 450, 482 | ENDL_TG, BAL_WD, MEG_FB, BAG2_BR | boss parts in overlay code |
  | 546 | MCH_00 | the only one with a model of its own: two grey boxes |

  Placed by hand, the dummy items and MCH_00 hang the map load and the rest show nothing. ITMMUSEN, a small radio,
  is spawned by the craft object of the cutscenes.
- The warship model is in the ROM three times and two copies (`9F85D0`, `9F9A80`) are never loaded; `9EBD80` is an
  unloaded copy of `9EC7B0`, and five animation files (`9971C0`, `997850`, `9979C0`, `997FC0`, `9AEE10`) are never
  loaded. Checked on the US ROM only.
- Stage and area names are pictures, not text. Gossick's "Vs.????" is a drawn label with no second, revealed name.
- A design chart headed "Bomber Base" in the corner of the US and European font texture (US ROM `64C3C0`).
  ![A design chart headed "Bomber Base" in Japanese and English, left in the corner of the font texture](img/hero/font_chart.png)
- "sbrk : can not change data segment space allocation!" and the editor's `<SAVE>` output lines.

## Region differences

- Europe matches the US ROM except map `04`, where two crystals are moved.
- Japan's object lists differ on 75 maps: it has far more full-health and extra-life pickups (59 and 56 against 7 and
  30), and the US ROM more enemies. The score needed for a 5 is higher in the US ROM on 67 maps.
- The stage-select table, the planet thresholds and the GAME START table are the same in all three.
- Text, read from the three scripts and compared by eye: Europe's strings are the US ones. Japan has Pibot hints for
  all four bosses where the US keeps only Endol's, and a cave hint the US lacks; the US has "Louie can kick the wall
  and jump high!" and 57 one-letter filler lines "a" in slots the translation left empty.
- The Sound Test label list names 31 BGM tracks in the US and 10 in Japan, and Japan has two placeholder labels,
  72 and 73 けつばんA/B ("missing number"). US "109 Washing Clothes B" is Japan's "selection sound B". Label strings
  only; not seen on screen.

## ★ BACKUP MEMORY TEST with paks

In BizHawk the status row reads `1 -1 -1 ...` with no pak and `0 0 0 0 0 1 0` with any pak. PAK DATA WRITE made no
note; its write stopped at a status check (`80056E9C`). With a Rumble Pak in, the rumble-ready flag `80056DF8` is 0.

## ★ Unused text, translated

Read off the US font texture (US ROM `64C3C0`, 256x256 4bpp, loaded in every scene); the European texture is the same.
The Japanese font sheet has no such chart. The Sound Test placeholders けつばんA/B are translated under Region
differences.

| Address | Text | Translation | Why it's unused |
|---|---|---|---|
| ★ New US ROM `64C3C0`, lower right corner | ボンバーベース | Bomber Base (with "Bomber Base" in Latin letters under it, then the character set again in boxed cells) | game text draws from the top three rows of the sheet; the glyph table was not traced |

## Open

- Textures were decoded on all three ROMs (1,618 on the US ROM) and looked through: no unused art was found.
  Animated-texture frames are only partly matched to their files, models are drawn un-posed, and the unloaded-file
  test was run on the US ROM only.
- No unused text was found, but a single unused line inside a used message would not show.
- The Bonus stages by real play, and the mission past its first stage on the European and Japanese ROMs.
- The hidden modes by real play, and the 24 treasures collected rather than written.
- Gossick earned by an unforced clear.
- The debug-flag trap through an ending reached by play, and past the first stage on the other two ROMs.
