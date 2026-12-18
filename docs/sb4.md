# Super Bomberman 4 (SNES, Japan): passwords and secrets

Everything here comes from disassembling the ROM (`tools/disasm.py`, coverage grown from Mesen 2 code/data
logs with `tools/sb4/cdl_fill.py`) and checking the results in Mesen 2 (`tools/sb4/*.lua`, run with
`tools/sb4/job.sh`). Prior art: the GameFAQs codes page and a published article on the game in `res/`. Marks: ★ **New** (in
neither), **Fixed** (prior art is wrong), **Known** (prior art has it; any detail added here is noted).

The game is HiROM, 2 MB, banks `$C0-$DF`, header title `SUPER BOMBERMAN 4`. One dump: `Super Bomberman 4
(Japan).sfc`, MD5 `df33e261104efee409de8f294d80ad6e`, CRC32 `3BBAEB19`. The menus quoted below are the
game's own text (the title menu is in English: NORMAL GAME / BATTLE GAME / PASSWORD).

## RAM that matters

| Address | Meaning | Evidence |
|---|---|---|
| `$7F:70A8` | password cursor, 0-3 | `$C2:A7CA`, `$C2:A870` |
| `$7F:70A9-70AC` | the four digits, stored as `(10 - digit) % 10`; table `$C2:AE74` turns them back | `$C2:A8A3` (store), `$C2:AE0D` (read) |
| `$7F:70BB` | the entered number as a 16-bit value (thousands digit first) | `$C2:AE1F` builds it, `$C2:A9CD` keeps it |
| `$0092` | normal-game stage index, `(world-1)*8 + stage-1`; also the password table index | `$C2:A9C5`, `$C1:004D` |
| `$01A4` | game mode: `$10` battle, `$30` normal game (constants at `$C0:0B3E`/`$C0:0B42`) | `$C2:AA79`, `$C1:9707` |
| `$024A` | battle start-position/block set 0-3 (`$024C` is used instead in the attract demo, and is never written) | `$C4:004C` |
| `$1F48` | gold-winner flag (7777) | `$C2:AAFE`, read `$C1:75CD`, `$C2:55D2`, `$C2:8BF8` |
| `$1F4C` | winner of the last battle round (player 0-4) | read `$C2:8C00` |
| `$7F:70B5` | power-up code world 1-5 (1019 ...); cleared when the player-2 slot initialises | `$C2:0360`-`$C2:0375` |
| `$7F:70B7` | "never tired" flag (5656) | `$C2:4473`, `$C2:4557`, `$C2:45F2` |
| `$7F:70BD` | wide item pool flag (0164) | `$C1:5DC0`, `$C3:196F` |
| `$7F:202B` / `$7F:202D` | battle stage selected (0-based) / number of battle stages, 10 or 12 | `$C1:A60C`-`$C1:A645`, `$C4:4040` |
| `$7F:7157`, `7159`, `715B`, `715D` | title-screen X counters (see the turbo trick) | `$C3:C83C` |
| `$0330`, `$0388` (+`$100` per player) | pad held / newly pressed; `$01D0` / `$01CE` are the OR of all players | `$C0:0921` |
| `$1EF2` | normal game started from pad 2 (1 = you play Black Bomberman, the `$0400` player, on pad 2) | `$C2:AACA`, `$C2:A0F5`; read `$C2:DEC3` |
| `$7F:1F06` | which normal-game player objects run: bit 0 `$0300` (White, pad 1), bit 1 `$0400` (Black, pad 2) | `$C2:DEC3`-`$C2:DECB`, read `$C2:E751`-`$C2:E785` |
| `$0322` (+`$100` per player) | character id: the battle character picked (`$1F2A-$1F32`), 0 (Bomberman) in the normal game. Characters 1-5 have a super attack (`$C2:43D3` dispatches on it) | `$C2:017B`, `$C1:8F29`, `$C2:43DD` |
| `$035C` / `$035D` / `$0332` (+`$100`) | rider type 0-15 / rider slot 1 or 2 (0 = on foot) / rider family, 1 for items `$30-$37` and 2 for `$38-$3F` | `$C1:6417`, `$C1:63F9`, `$C2:41C8` |
| `$0345` (+`$100`) | costume (item `$0F`): `$E8`-`$EF`, bit `$80` absorbs one hit; super attacks are off while it is set | `$C1:624F`, `$C2:43D3`, `$C2:112B` |
| `$03E2` (+`$100`) | "tired" timer after a battle character's super attack, `$A0` = 160 ticks of 4 frames (about 640 frames); no new super attack until 0 | `$C2:447B` |
| `$0340-$034B`, `$03D8` | player 1 power-ups: `$40` speed, `$41`/`$42` fire, `$43` bomb type, `$44` extra bombs, `$48-$4B` and `$D8` ability flags (see Riders) | `$C2:0540` |

## The password

Code: `$C2:A8C5` (START/A on the entry screen), `$C2:AE07` (read a digit), `$C2:AE1F` (digits to a number),
`$C2:A916` (table search), `$C2:A9E3` (special codes). `tools/sb4/password.mjs`
(`encode`, `decode`, `validate`, `all`) reproduces it.

- **There is no algorithm and no checksum.** The four digits are read as an ordinary decimal number
  (`$C2:AE1F`: d0×1000 + d1×100 + d2×10 + d3) and searched for in a table of **50 words at `$C2:AE9A`**
  (file `0x2AE9A`). A hit stores the index in `$0092`; a miss (`$C2:A926`) sends you back to the title.
- Up/Down change the digit under the cursor, Left/Right move, START or A confirms (`BIT #$1080`), B leaves
  (details under "Entering a password" below).
- The first 38 entries are stages 1-1 to 5-6 in order (index = (world-1)×8 + stage-1). After the search,
  `$C2:A9E3` compares the number against twelve values first; those do something else and never start a
  stage. Entries 38 and 39, which sit in the 5-7 and 5-8 slots, are two of them (7777 and 4622).
- So there are exactly **50 valid passwords out of 10,000**, one per stage and no alternates.
- The game shows a password only on the GAME OVER screen (CONTINUE / END), and it is simply the table entry
  for the current stage: `LDA $C2:AE9A,X` with X = `$0092`×2 at `$C2:A2B9`. Checked in Mesen: a game started
  with 5714 (1-4) and left to time out three times showed PASSWORD 5714.

  ![Game over in 1-4](img/sb4/game_over_password.png)

| Index | Code | Effect | Index | Code | Effect |
|---|---|---|---|---|---|
| 0 | 7352 | 1-1 | 25 | 4080 | 4-2 |
| 1 | 8831 | 1-2 | 26 | 2501 | 4-3 |
| 2 | 7255 | 1-3 | 27 | 5736 | 4-4 |
| 3 | 5714 | 1-4 | 28 | 3211 | 4-5 |
| 4 | 5289 | 1-5 | 29 | 5589 | 4-6 |
| 5 | 1352 | 1-6 | 30 | 8902 | 4-7 |
| 6 | 6892 | 1-7 | 31 | 0721 | 4-8 |
| 7 | 6722 | 1-8 | 32 | 3703 | 5-1 |
| 8 | 7793 | 2-1 | 33 | **2679** | 5-2 (GameFAQs: 2609) |
| 9 | 6428 | 2-2 | 34 | 2479 | 5-3 |
| 10 | 8492 | 2-3 | 35 | 4792 | 5-4 |
| 11 | 7490 | 2-4 | 36 | 6790 | 5-5 |
| 12 | 4370 | 2-5 | 37 | 1574 | 5-6 (final boss) |
| 13 | 6682 | 2-6 | 38 | 7777 | battle: gold winner |
| 14 | 4677 | 2-7 | 39 | 4622 | battle: set 1 |
| 15 | 4692 | 2-8 | 40 | 0520 | battle: set 2 |
| 16 | 4680 | 3-1 | 41 | 0903 | battle: set 3 |
| 17 | 2247 | 3-2 | 42 | 1019 | 1-1, full power-ups |
| 18 | 5725 | 3-3 | 43 | 1222 | 2-1, full power-ups |
| 19 | 7821 | 3-4 | 44 | 1107 | 3-1, full power-ups |
| 20 | 5890 | 3-5 | 45 | 0827 | 4-1, full power-ups |
| 21 | 7258 | 3-6 | 46 | 0107 | 5-1, full power-ups |
| 22 | 3379 | 3-7 | 47 | 1009 | ending |
| 23 | 6009 | 3-8 | 48 | 5656 | battle characters never tired |
| 24 | 5389 | 4-1 | 49 | 0164 | battle: wide item pool |

### Entering a password

Checked in Mesen with real button presses on pad 1, reading the cursor `$7F:70A8` and the digits
`$7F:70A9-70AC` every frame (the screen is set up at `$C2:A7CA`, the input handled by the shared menu
routine `$C2:B2CF` with the cursor table at `$C2:AE87`):

- The screen opens with **0000** and the cursor on the **first (left) digit**. It does not remember the last
  code: after B or after a wrong code it opens at 0000 / first digit again.
- **Up adds 1, Down subtracts 1**, and both **wrap**: Up on 9 gives 0, Down on 0 gives 9.
- **Right moves to the next digit, Left to the previous one, and both wrap**: Right on the fourth digit goes to
  the first, Left on the first goes to the fourth.
- Holding a direction repeats: one step at once, the next after 20 frames, then one every 5 frames, for the
  digits and the cursor alike.
- START or A checks the code (any pad; `$01CE` is all pads ORed). B goes back to the title.

So the shortest way to type a digit d is Up d times when d ≤ 5 and Down 10-d times otherwise; e.g. 7352 is
Down 3, Right, Up 3, Right, Up 5, Right, Up 2, START.

### What the special codes do (`$C2:A9E3`)

| Code | Sets | Then | Effect |
|---|---|---|---|
| 7777 | `$1F48 = 1` | title | In battle mode, the winner of the last round (`$1F4C`) gets a different palette: +`$18` at `$C1:75E9` (and `$C2:55EE`), plus the table at `$C2:8C6F` |
| 4622, 0520, 0903 | `$024A = 1, 2, 3` | title | Battle stages 1-10 load from a different table: four tables of 14 three-byte pointers at `$C3:6233`, `$C3:625D`, `$C3:6287`, `$C3:62B1` (picked at `$C4:004C`). Each set changes the start positions and the soft-block layout; stages 11 and 12 use the same data in every set |
| 1019, 1222, 1107, 0827, 0107 | `$7F:70B5 = 1-5` | normal game | World start from `$C1:0082` (0, 8, 16, 24, 32 = x-1). As each player starts, `$C2:0540` sets speed 5, fire 8, 8 bombs and every ability flag (`$48-$4B`, `$D8` = `$FF`), using the caps at `$C0:0B48`-`$C0:0B50` |
| 1009 | (jumps to `$C2:ABE4`) | ending | Plays the ending (`$C4:2256`) |
| 5656 | `$7F:70B7 = 1` | title | Skips `STA $E2,X` with `$A0` at `$C2:4479`, `$C2:455D`, `$C2:45F8`: the "tired" wait after a super attack (160 ticks of 4 frames, about 10.7 s) never starts. The super attacks belong to battle characters 1-5 (`$C2:43D3`, see Riders); the normal game plays as character 0, which has none |
| 0164 | `$7F:70BD = 1` | title | When a battle item is randomised (`$C1:5DB2`, `$C3:196D`), it is drawn from a 29-byte table at `$C1:5D87` (a draw range of 26, so its last three `$3F` entries never come up) (item types `$31-$36`, `$39-$3F`) instead of the 16-entry `$C1:5DA4` (`$32 $33 $3A $3C $3D $3E $3F` only). These are riders: the `$30` in the battle item lists is a random-rider egg (see Riders) |

Nothing but these codes writes `$1F48`, `$024A`, `$7F:70B7` or `$7F:70BD` (every reference in the ROM was
checked), so the battle flags stay set until reset and should stack (7777 + 0903 + 5656); stacking was not
tried in Mesen.

### GameFAQs codes, checked

Every code was typed with real button presses in Mesen from the password screen (`tools/sb4/pwcheck.lua`)
and the RAM above read 700 frames later.

| GameFAQs entry | As posted | Result |
|---|---|---|
| Levels 1-1 to 5-6 | 37 codes | 36 start the stage named. **Fixed:** "5-2 2609" is rejected (not in the table); the 5-2 code is **2679** (index 33; typed, `$0092` = 33, stage 5-2 loads) |
| "with all powerups" 1019, 1222, 1107, 0827, 0107 | | OK. Start at x-1 of world 1-5; player 1 RAM after: `$0340` = `05 08 08 01 07 .. .. .. FF FF FF FF`, `$03D8` = `$FF` (a plain start is `00 01 01 00 00 ...`) |
| View ending 1009 | | OK |
| Battle sets A/B 0520, 0903 | "different stages" | OK, but they do not change the stages: they change the start positions and blocks of stages 1-10 (sets 2 and 3) |
| Gold winner 7777 | | OK: round 2 of a COM battle, the round-1 winner (2P) is gold; without the code the round-1 winner keeps its colours ![Battle: the last round's winner is gold](img/sb4/gold_winner.png) |
| Super attacks without getting tired 5656 | | OK, played out (below) |

### Fuzz check against the real decoder

`tools/sb4/fuzz.lua` wrote every number 0000-9999 into `$7F:70A9-70AC` from one savestate of the password
screen, pressed START, and let the game's own compare decide (exec hooks on the hit at `$C2:A9C9` and the miss
at `$C2:A926`). **50 of 10,000 accepted**, exactly the table above with the same indices; the other 9,950
were rejected. `password.mjs` accepts the same 50 (`node tools/sb4/check.mjs <rom>` also checks the table against the ROM).

### 5656 in play

`tools/sb4/super5656.lua`: a normal game in 1-1, once from the plain title and once after typing 5656 (which
set `$7F:70B7` = 1). In both runs the character id `$0322` was set to 1 by hand, which turns Bomberman into
battle character 1 (its sprite is in the pictures), then the super attack (hold B, then tap a direction; `$C2:4418` fires on a new direction
press with B held) was tried every 40 frames for 800 frames:

| | Super attacks done (frame) | Tired timer `$03E2` after the first |
|---|---|---|
| no code | 7, 647 | `$A0`, counts down 1 per 4 frames, 0 at about frame 647 |
| 5656 | 7, 127, 247, 367, 487, 607, 727 | stays 0; the only limit is the attack itself (120 frames) |

Without the code the character slumps into the tired pose for ten seconds after the attack (top row, frames 1,
120 and 240 after the first attempt); with 5656 it attacks again as soon as the last one ends (bottom row).

![5656: tired without the code, attacking again with it](img/sb4/super_attack_compare.png)

## New finds

- ★ **4622 is a third battle set.** `$024A` takes 0-3, and 4622 sets 1 (`$C2:AB06`). Set 1 puts all five
  players in the middle of the arena. All four sets for stage 1, from the left 0 (default), 1 (4622), 2 (0520),
  3 (0903); the three codes were typed for real, and each arena matched the one with `$024A` written by hand
  pixel for pixel:

  ![Battle stage 1 in sets 0-3](img/sb4/battle_sets.png)
- ★ **0164 widens the battle item pool** (table above). In Mesen a battle with 0164 drew item `$36`, which
  is not in the normal pool.
- ★ **Why there is no 5-7 or 5-8 code.** The table has a slot for every stage up to 5-8, but slots 38 and 39
  hold 7777 and 4622, and those are caught as special codes before the stage would start. World 5 has six
  stages; with `$0092` set to 38 or 39 by hand the game loads the empty final-boss arena with no boss, which
  are the filler levels (Known). 40 and up give a black screen.

  ![Stage slot 38 (5-7)](img/sb4/filler_5-7.png)
- ★ **The title X trick, exactly.** `$C3:C83C` runs on the title menu (while `$7F:7114` ≠ 0) and counts X
  presses: `$7157` is the time since the last press, and every press 7, 8 or 9 ticks after the previous one
  adds 1 to `$7159`; any other gap clears it. At 48 (`CMP #$30`, `$C3:C8A8`) it stores 12 in `$7F:202D`
  (the battle stage count, normally 10 from `$C4:4040`) and plays sound 9. The title runs at 30 fps at first,
  so a "tick" is two frames; but after 16 X presses in a row (`$715B` ≥ 16, `$C2:D560`) the villains'
  silhouettes under the logo stop being drawn and the title speeds up to 60 fps, where a tick is one frame.
  Net effect: any **turbo X at a 7, 8 or 9 frame period** (6.7-8.6 presses a second) unlocks stages 11 and 12 after
  exactly **64 presses** - the first 16 are the ones that clear the silhouettes, too close together to count, and the 48
  counted ones follow (Mesen, Japan, counted inside the routine: 64 presses every time, 442, 505 and 568 frames at 7, 8 and
  9 frames per press; 63 presses leave `$7159` at 47 and do nothing). 6 and 10 frames never count. A Super Joycard does it,
  but so does any turbo pad set to that rate. After the unlock the stage select wraps to STAGE 12 はたはたとりとり
  ("flag grab") and STAGE 11 とろっこやろう ("mine-cart guy"), and both load (Known: GameFAQs and others).

  ![Stage select after the turbo trick, and stage 11](img/sb4/stages_11_12.png)
- ★ **Starting from pad 2 plays as Black Bomberman.** If the START/A that confirms a normal game (title
  menu or password) comes from a pad other than pad 1 (`$C2:ADC2`: pressed in `$01CE` but not in pad 1's
  `$0388`), `$7F:70C0` and then `$1EF2` are set, and `$C2:DEC3` starts only the `$0400` player: Black
  Bomberman, at the top right, on pad 2. Pad 1 then does nothing (pressing it moves nobody; checked in Mesen
  with pad 2 in its own slot, `$0430`). Normally (pad 1) only White Bomberman, `$0300`, at the top left.
  Left: started from pad 1; right: from pad 2.

  ![1-1 started from pad 1 and from pad 2](img/sb4/pad2_start.png)
- ★ **Tapping X hides the title villains.** 16 X presses with gaps under 32 ticks (`$715D`) remove the dark
  silhouettes under the logo until you stop.

  ![The title before and after 16 X presses](img/sb4/title_x_taps.png)

## ★ Riders

Traced in the code and forced in Mesen (New). A rider is an item, `$30-$3F`; the low nibble is the rider type.
Each player keeps it in `$5C` (type), `$5D` (slot 1 or 2, global slots `$1ED5`/`$1ED6`) and `$32` (family: 1 for
`$30-$37`, 2 for `$38-$3F`). Up to two more caught riders trail behind the player (`$52`/`$54`/`$56`, follower
object `$C2:6143`, capped at `$C1:6437`).

How a rider is caught:

1. An enemy dies: `$C0:73AB` calls `$C4:4882`, which reads the enemy's 4-byte record through the pointer table
   `$C4:6FAA` (index = the enemy object's `$18`). Byte +1 is the score (table `$C4:48D4`: 0, 100, 200, 400, 800,
   1000, 2000, 4000), +2 the rider type, +3 a follow-up enemy type.
2. If the rider type is not 0, `$C0:73D1`-`$C0:73E1` spawn the item object `$C1:5C81` with item `$30` | type. It
   lands as map tile `$0940` + id (`$C1:5F3C`). So no enemy can give rider 0.
3. Walking onto the tile: `$C2:4A61` looks the item up in `$C1:60A0` (64 entries of 3 bytes). Ids `$30-$37` go to
   `$C1:6417`, `$38-$3F` to `$C1:63F9`; both set `$5C` and `$32`, and `$5D` comes from `$C2:41C8`-`$C2:41E2`. A
   second pickup becomes a follower.
4. A follower hit by fire drops its rider again (`$C2:65E8`, code the listing had not reached): it spawns
   `$C1:5A53` with the item family and the rider id.
5. Battle: a revealed item with `$20 & $30 = $30` (`$C1:5CB9`) goes to `$C1:5DB2`, which swaps it for a draw from
   `$C1:5DA4`, or from `$C1:5D87` after 0164. The `$30` in the battle item lists is a random-rider egg.

Forced in 1-1 (password 7352): tile `$0940` + id for every id `$30-$3F` written next to player 1 (`$7E:2800` +
`$0046`) and walked onto. Each gave `$035C` = id & `$F`, `$035D` = 1, `$0332` = 1 or 2, and a mount (rider 8 looks like rider 9). Rider D has
no picture: the Y press used it up first.

Enemy → rider (record address in the `$C4:6FAA` table, rider item):

| Enemy | Record | Rider | Enemy | Record | Rider |
|---|---|---|---|---|---|
| 1 | `$C4:702C` | `$33` | 14 | `$C4:7060` | `$35` |
| 2 | `$C4:7030` | `$32` | 16 | `$C4:7068` | `$3D` |
| 4 | `$C4:7038` | `$3A` | 18 | `$C4:7070` | `$36` |
| 7 | `$C4:7044` | `$39` | 23 | `$C4:7084` | `$31` |
| 8 | `$C4:7048` | `$3B` | 24 | `$C4:7088` | `$3F` |
| 9 | `$C4:704C` | `$3C` | 25 | `$C4:708C` | `$3E` |
| 10 | `$C4:7050` | `$34` | 38 | same record as 23 | `$31` |

The other enemies give none. Enemy 5's follow-up is enemy 5. Entries 29-41 look like boss parts or objects.
Riders 0, 7 and 8 come from no enemy.

What each rider does. The Y button runs the table `$C2:465F` (16 entries of 3 bytes) through `$C2:4625` while
`$5D` ≠ 0; the passive effects are compares on `$5C` in the game's code:

| Rider | Y button | Passive |
|---|---|---|
| 0, 7, 8 | null entry | none |
| 1 | none (`$C2:468F`) | can't lay bombs (`$C0:296C`, `$C2:32BA`) or kick (`$C2:433E`); its own rule for passing bombs (`$C2:4EB5`) |
| 2 | none | passes soft blocks (`$C2:4ED9`) and survives standing in one (`$C2:1636`) |
| 3 | none | its bombs get type 2, as with item `$02` (`$C2:5129`) |
| 4 | `$C2:4691` (state `$C2:26E0`) | |
| 5 | `$C2:46AF` (spawns `$C1:6A3F` when `$90` ≠ 0) | |
| 6 | none | its bombs get the fire cap minus 1 (`$C2:5111`, cap `$C0:0B48`) |
| 9 | none | acts as the `$48` punch (`$C2:48E5`) |
| A | none | acts as the `$4A` kick (`$C2:434F`); only `$C0:52BE` also treats it as `$4C` bomb pass, while `$C2:193C`, `$C2:219F`, `$C2:25EA`, `$C2:33A9` and `$C2:4EA1` treat it as without |
| B | none | top speed (`$C2:2F44` → `$C0:0B50`) |
| C | `$C2:47D3`: a row of bombs in the facing direction | |
| D | `$C2:476C`: spawns `$C1:3238`, sound `$2B`, and uses up the rider (forced: gone after Y) | |
| E | `$C2:46D0`: spawns `$C1:2CFF`, one at a time | |
| F | `$C2:471E`: spawns `$C1:2F21`, one at a time | |

Y in play (Mesen, 1-1, each rider forced through its tile as above, player 1 turned to a free cell, Y pressed once):

- **4: a dash.** Bomberman charges in the facing direction (player state `$C2:26E0`) at 4 pixels a frame (table
  `$C2:2840`), about 4.5 times his walking speed on the mount. Y (`$C2:4691`) gives the dash `$58` = `$38`, 56 frames,
  so at most 224 pixels or 14 cells; it ends at `$C2:2786` when the time runs out or a frame's move is blocked. Down a
  lane of 2 free cells he went from y `$30` to `$4F` in 8 frames and stopped at the hard block. Across the open 1-8
  boss arena he crossed 7 cells (x `$8D` to `$1F`) in 29 frames and stopped at the wall with 27 frames left, so in a
  real lane the dash ends at the first block, wall, bomb or enemy. A bomb is a block to it: dashing at his own bomb
  he stopped beside it, and the bomb stayed put until it went off. The dash state never runs the kick check
  (`$C2:4307`), so it does not kick even with the kick ability; holding the direction through the dash kicks the
  bomb only on the next frame, when he is walking again. Dashing into a dinosaur cost the rider and left
  the dinosaur unhurt.
  ![Rider 4: facing down, then 2, 6 and 10 frames after Y](img/sb4/rider_34_dash.png)
- **5: every soft block on the map burns.** Y spawns `$C1:6A3F` while `$90`, the soft-block count (counted at stage
  start by `$C4:189E`, lowered at `$C1:42D9`), is not 0. Flames break out on blocks all over the stage, one after
  another, until none are left, and the hidden items lie in the open: one press burned all 28 blocks. With no blocks
  left, Y does nothing.
  ![Rider 5: before Y, then 24, 64 and 128 frames after](img/sb4/rider_35_burn.png)
- **C: a line of bombs.** One normal bomb on the player's own cell, then one on each free cell in the facing
  direction, until a block (tile bit `$0800`, `$C2:4824`) or the player's free bombs (`$0341`) run out. With 1 bomb
  it laid 1; with `$0341`/`$0342` forced to 5 it laid 3, down to the hard block. They go off like any bomb.
  ![Rider C with 5 bombs: facing down, then 6, 48 and 96 frames after Y](img/sb4/rider_3C_bombs.png)
- **E: a fireball.** A flame flies down the facing lane (object `$C1:2CFF`) and ends as a white puff at the lane's
  end; it lasts as long as the lane is long (15 frames for 2 cells). One at a time: Y is refused while `$03C6` = 1
  and works again once it is over. It slows the enemy it reaches: the dinosaur's own code (`$C1:CB29`) looks for the
  fireball's end puff on its cell (`$C1:CB4D`, the only such check in the game) and sets `$31` bit 0 with `$56` = `$F0`; `$C1:F703` counts `$56` down, blinking the
  sprite every 8 frames, and `$C1:F2F8` lets it move only 1 frame in 8 meanwhile. In play the dinosaur crept about 15
  pixels in 240 frames, where one not hit walked 1 pixel every 2 frames, then walked at full speed again. No kill, no
  points. The check is shared: 67 calls reach it, from the common enemy walkers (`$C1:C96E`, `$C1:CA1A`, `$C1:EF59`)
  and the enemy code at `$C4:75C7`-`$C4:A70D`. The enemies of 2-1 and 4-1 were slowed the same way, creeping 13 and
  14 pixels in 224 frames against 64 and 89 without Y. Bosses are not: their code never calls `$C1:CB29`, and in 1-8
  the fireball flew past the boss to the wall while it moved as it did without Y.
  ![Rider E: facing down, then 6, 16 and 32 frames after Y](img/sb4/rider_3E_fireball.png)
- **F: music notes.** Dark notes with red flecks come out around the rider (object `$C1:2F21`, 46 frames here), one at
  a time like E. Aimed at a dinosaur, the notes reached its cell and ended in a white ring and grey specks (their own
  end graphics); the dinosaur's record stayed the same as in a run without Y. No enemy code checks for the notes.
  ![Rider F: facing down, then 6, 16 and 32 frames after Y](img/sb4/rider_3F_notes.png)
- **D:** Bomberman jumps off, and the mount moves ahead a little and blows up in a big cross-shaped blast, which
  killed a dinosaur in one run and burned a soft block in another.

Against another player (battle, player 2 moved in line): E halves player 2's speed (+`$E4` = 2 and +`$E6` = `$40`
at `$C1:2ED0`, speed level 7 at `$C3:2C10`): it walked 1 pixel every 2 frames instead of 1 a frame, and the flag
cleared about 272 frames after the hit. F makes player 2 dance in place (+`$C0` bit `$20` at `$C2:59BF`, then states
`$C2:0D83` and `$C2:0DDC`): it turns to face the screen and dances for 198 frames, unable to move. Neither does
damage. The Y routines (`$C2:4691`-`$C2:488F`) don't touch the ability flags below.
![Rider E against player 2: top without Y, bottom with Y, every 16 frames; the hit player walks at half speed](img/sb4/rider_3E_player.png)
![Rider F against player 2: top without Y, bottom with Y, up to 64 frames after; the hit player dances in place](img/sb4/rider_3F_player.png)

**Power-up abilities.** Mapped from the code that drops a dead player's items (`$C2:3A17`, `$C2:537A`) and played
with the flags written in:

- `$4A`, item `$0E`: **kick.** `$C2:4307` runs every frame on foot; walking into a bomb (tile `$C900`) while holding
  the direction sends it sliding (+`$1C` = 2, `$C2:43C4`), 2 pixels a frame, until something stops it. The bomb slid
  4 cells to a soft block; with the flag clear it stayed put.
  ![Walking into a bomb: top without kick, bottom with kick, 0, 6, 12 and 24 frames on](img/sb4/power_kick.png)
- `$48`, item `$0D`: **punch** (a red boxing glove). Y next to a bomb (`$C2:48E1`, +`$1C` = 1 at `$C2:4943`) throws it 3 cells in a short
  arc (about 15 frames), over a soft block if one is in the way; the fuse stops while it flies. Bomberman stands
  still for about 10 frames.
  ![Y beside a bomb with a soft block behind it: top without punch, bottom with punch, every 4 frames](img/sb4/power_punch.png)
- `$D8`, item `$12`: **a shove** (a "P" icon). Y lunges Bomberman about 14 pixels into the cell in front (`$C2:2216`,
  about 36 frames). A player there (`$C2:49E2`) flashes white and is knocked back 4 pixels a frame in the lunge's
  direction for about 15 frames (`$C2:1F36`, 12 steps on 3 frames in 4), up to 3 cells, stopped by blocks; he can't
  lay bombs, use Y or kick meanwhile, but still dies in a flame, and he loses no items. Nothing else in the game
  uses this state. With a bomb in front nothing happens, unless `$48` is held too: then the bomb is punched and he
  lunges into the freed cell.
  ![Y facing player 2: top without the shove, bottom with it, every 4 frames](img/sb4/power_shove.png)
  ![The shove knocking player 2 down one cell to the next soft block, every 4 frames](img/sb4/shove_push.png)
- **Item names.** The game never writes these items' names: its only item list (MANIAC mode's item settings) shows
  icons and counts. Item `$0D` is a red boxing glove and item `$12` a "P"; the cut debug menu (`$C4:6E6A`) has the
  words PUNCH and PUSH, which fit them.
  ![Item $0D (left) and item $12 (right)](img/sb4/item_icons_glove_p.png)
- `$49`, item `$07`: the glove (`$C2:3CFC`).
- `$4B`, item `$0A`: walk through soft blocks (`$C2:4ECA`, `$C2:217D`); code only.
- `$4C`, item `$0B`: walk over bombs (`$C2:4EA6`); code only. Picking up kick clears it and picking it up clears kick
  (`$C1:62F5`, `$C1:6339`).
- `$43`: the bomb type, copied into each bomb (`$C2:5122`).
  - Type 1, item `$06`: **remote.** The bomb has an antenna and waits (`$C1:1F8C`, fuse held) until the owner presses
    B (`$C1:37E9`); it went off the frame after B, 216 and 362 frames after it was laid, where a normal bomb goes off
    at 127.
    ![Top a normal bomb, bottom a remote bomb, at the same moments after laying: the normal one goes off on its fuse, the remote only after B](img/sb4/power_remote.png)
  - Type 2, item `$02`, also forced by rider 3: **piercing.** The flame burns every soft block in its path and goes on
    to the end of its range; only a hard block stops it. In the flame loop (`$C1:403A`) a soft block (`$C1:4107`) or
    a burning one (`$C1:4065`) ends a normal flame, while type 2 jumps on to `$C1:40E5` and spends one step of range.
    With fire 6 along a top row of 4 soft blocks, a gap and one more block, a normal bomb burned 1 block and a
    piercing bomb all 5.
    ![The same battle row 128, 140, 152 and 168 frames after laying: a normal bomb (top) burns one soft block, a piercing bomb (bottom) burns all five](img/sb4/power_pierce.png)

**Riders have no super attack.** The super attack belongs to the battle character in `$0322`: `$C2:43D3` returns
at once while a costume is on (`$45` ≠ 0), then jumps through the table `$C2:43FB` on `$22 & 7`: character 0
(Bomberman) has none (`$C2:4416`), 1-5 go to `$C2:4418`, `$C2:449E`, `$C2:44FC`, `$C2:4582` and `$C2:45CF`. A
character id of `$80` and up gets no item pickup and a tired time of `$50` (`$C2:446C`, `$C2:4A6C`, `$C2:51D0`,
`$C2:3DFF`).

**Item `$0F` is a costume.** `$C1:624F` sets `$45` = `$E8` | (random & 7). Even values turn Bomberman into a girl
in a hat, odd ones into an old man (the palette table `$C2:0718` alternates `$CA:2852` / `$CA:4852`). Bit `$80`
absorbs one hit (`$C2:112B`), and the costume then flies off as item `$0F` (`$C2:5594`). Forced in 1-1 with
`$0345` = `$E8`-`$EF`; B, Y and A did nothing in costume. Only battle item lists place it.

## Debug and unused content

- **Debug parameter menu text** at `$C4:6E6A` (Known): a build stamp `96-02-29 21:38` and the list
  PARAMETER / EXIT / WHO'S PRM / FIRE LEV / BOMBCOUNT / BOMBTYPE / SPEED / PASS BOMB / PASS WALL / PASS 16SEC /
  STOP TIME / PUSH / PUNCH / KICK / POW GLOVE / HEART / NODEATH (`#` = space, `&` = new line, `$` = end).
  Nothing references it: no 16- or 24-bit pointer to `$C4:6E40`-`$C4:6F9B` exists anywhere in the ROM, and
  the only nearby reference (`LDA #$6FAA` at `$C4:4533`/`$C4:4884`) is the enemy record table that follows
  the text (see Riders). The menu code itself is gone, so there is no way in. Round 2 looked for anything else left of it:
  - **No text printer.** The text uses `#` for a space, `&` for a new line and `$` as the end. No routine in
    the ROM compares a character with both `$26` and `$24` (no `CMP #$26` within 48 bytes of a `CMP #$24`, raw
    search, disassembled or not), and this is the only string in that format anywhere in the ROM.
  - **The font survives** (Known, the "unused font"): 64 2bpp tiles at `$D1:BC16`, tile n = character
    `$20`+n, in which `#`, `$`, `%` and `&` are blank tiles. It is loaded with the battle graphics (DMA of
    `$D1:BC15`-`$D1:EFA2`) to VRAM word `$5000`, the BG3 character base in battle, but BG3's map there is
    tile `$6E` throughout, so it is never shown. Drawn with this font, the text would look like the mock-up below
    (made by `tools/sb4/unused_img.py`; the game itself never draws it).
  - **No parameter table.** The entries after EXIT / WHO'S PRM are the player power-up fields (`$0340`
    speed, `$0341` fire, `$0344` bombs, the ability flags ...), but no table of those offsets in menu
    order exists (searched as bytes and as words, with and without the `$03` high byte).
  - **No leftover flag.** RAM that code reads but nothing writes (scan of the disassembly) gives no
    NODEATH, STOP TIME or similar switch; the closest is `$7F:70E4`, read at `$C3:4106`/`$C3:4188`, which
    would let a cut-scene skip itself as if START were pressed. Nothing writes it, but it belongs to the scene
    code, not to this menu.
  - The byte after the closing `$` (`$C4:6FA9`) is `$6B` (RTL), just before the enemy record table at
    `$C4:6FAA`: probably the tail of the removed code.

  So nothing usable is left: no IPS or PAR code can bring back a menu whose code is not in the ROM. What the
  menu edited can be had directly with PAR codes on the player fields above (for example `7E0341:08` for
  fire 8; not tried), which is what the power-up passwords already do.

  ![The PARAMETER text drawn with the unused font (mock-up)](img/sb4/unused/debug_menu_mockup.png)
- **Unused item icons** (Known: the Power Bomb left over from Super Bomberman 2 and the "?" item). Both
  are raw 4bpp 16×16 icons in the battle item sheet: Power Bomb at `$D1:C558`, "?" at `$D1:C598` (tiles t,
  t+1, t+16, t+17; found with `tools/sb4/findtile.py` from the published pictures). The sheet starts at `$D1:C018`
  and goes to VRAM word `$2800` in battle, so they are BG tiles `$2AA` and `$2AC`; no battle tilemap dumped
  during play used them. Shown with the battle item palette (CGRAM palette 4, `tools/sb4/battle_cgram.bin`):

  ![Power Bomb and question-mark icons](img/sb4/unused/item_icons_D1C558_D1C598.png)
- **Unused font** (Known): `$D1:BC16`, 64 2bpp tiles, loaded to BG3 in battle and never shown (see
  the debug menu above).

  ![The unused 2bpp font](img/sb4/unused/debug_font_D1BC16.png)
- **What a coverage sweep leaves.** `tools/sb4/cover.lua` played every stage 1-1 to 5-6 from its password
  with a random bot (3000 frames each), all 12 battle stages, the ending (1009), two power-up codes and the
  attract mode, and saved Mesen's code/data log; with round 1's logs that is 62 runs. `tools/sb4/unused.py`
  merges them: 1,338,317 of 2,097,152 bytes were read as code or data (DMA reads count), 758,835 never were (that list came from dumps that were off by one byte; see round 3).
  The unread part is not "unused": the bot dies early, never catches a rider, never sees most boss phases
  or the between-world scenes, and many of the unread blocks are enemy and boss sprite sheets of that kind
  (for example `$C5:FF1C`-`$C6:3FFF`, `$C6:8800`-`$C6:FFFF`, `$CD:2F80`-`$CD:717F`, `$CE:FEB6`-`$CF:3D41`,
  `$D7:6C3A`-`$D7:DB3A`, `$DD:24CA`-`$DD:86D4`, `$DE:9C93`-`$DE:FFFF`). None of them was confirmed unused, so
  no New unused graphics are claimed; the list is in the sweep's output and is the place to start. Palettes
  were not swept.
- **Sound driver banner** at `$DE:744D` (Known): `SFX SOUND DRIVER Ver 2.28 (C)1993-95 Hudson Soft`,
  `Program : LU.Iwabuchi`, `Driver : Kazumi-TYPE`.
- **Filler stages 5-7, 5-8** (Known; see above for why no password reaches them).
- ★ **Riders 7 and 8.** No enemy record gives items `$37` or `$38`, neither battle pool holds them, and no stage list
  places them. Their Y entries (`$C2:4674`, `$C2:4677`) are null and no code tests `$5C` for 7 or 8. Forced as tiles
  `$0977` / `$0978` in 1-1, both can be ridden: rider 7 is a pink creature, rider 8 looks like rider 9's striped mount.

  ![Rider 7](img/sb4/rider_37_unused.png)
  ![Rider 8](img/sb4/rider_38_unused.png)
- ★ **Rider 0.** Item `$30` is only the battle egg, swapped for a real rider before it is shown (`$C1:5DB2`), and
  `$C0:73BE` skips a rider type of 0 from enemies. Its own mount, a pink round one, shows only when forced (tile
  `$0940` in 1-1).

  ![Rider 0](img/sb4/rider_30_unused.png)
- ★ **The costume in the normal game.** Item `$0F` is placed only by battle item lists (stage 10 in every
  set), never in a normal stage. Forced in 1-1 it works there too (left: an even value, right: an odd one). Only
  two looks exist, so `random & 7` gives eight values where two would do.

  ![The costume in 1-1](img/sb4/costume_item0F.png)
- ★ **Super-attack table entries 6 and 7** (`$C2:43FB`) point at the empty routine, and a ninth entry
  (`$C2:4413`) can't be indexed after `AND #7`. Static.
- ★ **Items no list places.** No list, pool, enemy or code path places `$00`, `$1B-$1F`, `$20`, `$22-$2F` (the bomb
  types at `$C1:6189`, `$2D` speed down at `$C1:6204`), `$37` or `$38`. The bomb types may come from the Maniac item
  menu, which was not checked, so only `$37` and `$38` are claimed. Static.

## Not verified

- **Catching a rider in play.** The catch was traced in the code and forced through the item tile; a random bot
  never caught one in play.
- **Enemy names for the `$C4:6FAA` indices.** Not matched; a hook on `$C4:4882` and the enemy object's `$18` in
  each stage would give them.
- **Battle characters 5-7 and their names**, and the 2-player start on boss stages in play.
- No sound test or other debug entry was found in the title, password or battle-menu input code; the rest
  of the game was not searched for button combinations.

## Hidden-content sweep (round 3)

Six passes over the Japanese ROM. The English ROM was checked wherever its code is the same (see
[sb4en.md](sb4en.md)). Tools: `tools/sb3/sweep.py` (dead code, pad scanner, flag scanner; shared with SB3),
`tools/sb3/strings.py`, `tools/sb3/monkey.lua`, `tools/sb3/watch.lua`, `tools/sb3/sheet.py`, `tools/sb4/maps.lua`
and `tools/sb4/par.lua`. Raw outputs are in `disasm/sb4/` (`dead.txt`, `pads.txt`, `flags.txt`, `strings.txt`).

**The old logs were off by one byte.** `lib.lua` dumped Mesen's 0-based code/data table from index 1, so every
flag landed one byte early (see sb3.md). The listing had been grown from those dumps, which is why it decoded
operands as opcodes in places (for example the title X code at `$C3:C84A`). `lib.lua` is fixed, and `disasm/sb4/`
was rebuilt from a fresh `entries.txt`. The merged log comes from 70 runs (rounds 1-2, Mesen's `.cdl`, a
2-player random run and this round's menu runs) and covers 127,720 code bytes. The round-2 note that "Mesen marks
DMA blocks one byte early" was this bug.

### Dead code

- ★ **New (coverage round): the mouse / Super Scope warning.** `$C1:BCDD` reads each port's device ID and, on
  anything but a pad, shows a full screen (`$C1:BD4A` → `$C4:3BC0`): このゲームは、スーパーファミコンマウスやスーパー
  スコープを使うことはできません。, a crying girl at a TV next to Bomberman. Checked at boot and at five menu points.
  Mesen with a SNES Mouse in port 2: it comes up at frame 117 and Start doesn't leave it.
  ![The warning](img/sb4/mouse_warning.png)
- ★ **New (coverage round): a player auto-walk.** `$01B4`/`$01B6` (players 1/2) take a target cell (`$44 + 2x + 64y`);
  `$C0:15DA`/`$C0:1620` then turn it into a list of pad presses and walk the player there in scripted-input mode.
  Nothing writes a target, so it looks like a cut-scene or demo hook. Forced in 1-1 (`$01B4` = `$00C8`), player 1
  stepped right on its own and stopped at a block.
- Coverage of the reachable code after a round of input-only play: 83.6%; most of the rest is battle round-end and
  match-decided paths, and the dash bomber's between-round sequence (`$C2:7FD0`), an ordinary rule never played out.

**471 entry points never ran**:

| Class | Count |
|---|---|
| only from code that never ran | 327 |
| pointer/table only (object states, menu handlers) | 68 |
| no reference | 68 |
| referenced by code that ran | 8 |

What stands out:

- **The Maniac battle setup (Known content; it was just uncovered).** The battle-menu dispatcher
  `$C1:9725` indexes a six-entry table at `$C1:BB26` by `$7F:2004`. Entries 3-5 (`$C1:AB08`, `$C1:ADBC`,
  `$C1:BB40`) had never run. Forcing the index from the title (an exec hook at `$C1:96F5`) brought up these
  screens:
  - アイテムを設定してね, "set the items": 15 battle items with a count each, out of 60 (`$7F:2054`+).
  - 各キャラのHPをきめてね, "decide each character's HP": 1-5PLAYER (`$7F:2045`-`2049`, copied to
    `$1F16`-`$1F1E` and then to player +`$D2` at `$C1:9117`/`$C2:019A`).
  - A direct battle start.

  EXIT on either list leads to マニアックステージの設定をしてね ("set up the Maniac stage": アイテムセレクト /
  ハンデキャップ / バトルスタート). So these are the third battle mode's (Maniac) own setup screens, not hidden
  ones. Earlier coverage had never entered that mode.
- **★ New: a dormant exit at `$C3:CF94`.** The screen loop at `$C3:CF16`-`$C3:CF90` (entered from `$C1:11B5`, seen
  running in the Maniac runs) ends with `JML $C3:CF16`. Right after it is an unreferenced tail: if A, B or Start
  is pressed (`BIT #$9080`), it fades out over `$30` frames and returns. Nothing jumps there. Static only; which
  screen it belongs to was not pinned down.
- **★ New: battle stage table entries 13 and 14.** The four 14-entry tables at `$C3:6233` end with two pointers to
  stage 1's record (`$C3:62DB`). The stage select stops at 12, so they are never chosen. Forced, they load stage 1
  (maps below).
- The other no-reference blocks are object and AI helpers (`$C0:5D57`, …) and short stubs. `$C1:2CFF` and `$C1:3238`
  are rider objects, spawned through immediates by the Y actions of riders E and D (see Riders).

### Input codes

145 hits; most are object fields read through `$30,X`/`$88,X`. Of the pad reads proper (`$01CE`/`$01D0`, `$0330`
and up), these never ran:

- `$C1:A52F`, `$C1:AF25`, `$C1:B1E7`, `$C1:BE73`: the Maniac setup menus above (cursor and EXIT).
- `$C3:3426`-`$C3:36E7`: an interactive scene. B (`$8000`) speeds a scroll up (`$017A`, capped at `$19`), and
  Left/Right (`$0100`/`$0200`) steer `$0178` through tables at `$C3:367C` and `$C3:36BA`. It belongs to the
  between-world scene code next to `$7F:70E4`, which no run reached.
- `$C2:80A9`, `$C2:DAB2`, `$C3:40FC`, `$C3:CF96`: "A/B/Start to continue" checks in uncovered scenes. The last is
  the dormant exit above.

The known codes come up as expected: the title X counter `$C3:C83E`/`$C3:C871` and the password screen. **No new
button sequence, held combination or rhythm counter.**

### Unset flags

`sweep.py flags` finds 47 candidates: 9 never written directly and 38 written only by unreached code. A write
watch (`tools/sb3/watch.lua`) ran through a 1019 game and a battle, 5,000 random frames each. Then each flag that
was never set non-zero was poked on its own:

| Address | Read at | What it does when set | Status |
|---|---|---|---|
| `$0274` | `$C1:0766` | **Start pauses without the PAUSE! label**: the pause code skips loading the label's position into `$0180/$0182`. Checked in Mesen, JP and EN (PAR `7E0274:01`) | ★ New |
| `$00A0` | `$C41AAC` | a buffer copy at `$C4:1AB4` takes the `EOR #$FFFF` path at `$C4:1B77` (inverted words) | no visible change in a stage or a battle; unverified |
| `$01C2` | `$C4:1E31` | forces the odd-frame half of a double-buffered table switch (`$0130-$0134`) | no visible change |
| `$0352`/`$0452` | `$C2:E3CC` | object field +`$52` = 6 for both players ends a wait | object fields, written indexed; not a flag |
| `$0796` | `$C2:5A5B` | read only by dead code | — |
| `$7F:70E4` | `$C3:4106` | lets the between-world scene skip itself as if B were pressed (round 2) | scene not reached; unverified |

The 38 "written only by unreached code" are the between-world scene (`$7F:70DF`-`$7F:7111`), the Maniac and
Championship menus (`$7F:2012`, `$7F:202B`, `$7F:70A6`) and boss code.

### Text

The game draws almost all of its text as tile graphics. The menu-value printer `$C1:BB49`/`$C1:BB76` draws short
tile-index strings (rule values, counts) through a 3-byte pointer list in `[$5C]` and a tile table in `[$54]`
(`$D6:89CC`). Five lists were logged on the battle menus (`$C1:C2D4`, `$C1:C2FC`, …). It holds digits and
symbols, not words. **The only ASCII strings** (`tools/sb3/strings.py`) are:
- the debug PARAMETER text at `$C4:6E69` (Known; never read);
- the multitap BIOS IDs at `$C0:FB00`-`$C0:FC9F` (never read);
- the header.

There are no unused dialogue strings. Japanese seen on the screens this round, with translations:
- ステージをえらんでね: choose a stage
- アイテムを設定してね: set the items
- 各キャラのHPをきめてね: decide each character's HP
- マニアックステージの設定をしてね: set up the Maniac stage
- アイテムセレクト / ハンデキャップ / バトルスタート: item select / handicap / battle start
- あと60コ: 60 left
- いつもの: "the usual", stage 1's name
- はたはたとりとり: flag grab, stage 12

### Maps

These are rendered from the game (`tools/sb4/maps.lua`), with the record addresses from the tables. A battle
stage record is 34 bytes. It holds pointers to the BG and layout data in `$D6`/`$D7` (different for each set) and
to plain lists in `$C3` (hidden items, start positions, stage objects), decoded under Stage records below.

- **Battle**, sets 0-3 × all 14 table entries (`$024A` and `$7F:202B` written at the stage select):
  ![Set 0](img/sb4/maps/battle_set0.png)
  ![Set 1](img/sb4/maps/battle_set1.png)
  ![Set 2](img/sb4/maps/battle_set2.png)
  ![Set 3](img/sb4/maps/battle_set3.png)
  - Entries 13-14 are stage 1 again.
  - Stages 11 and 12 use the same record in every set.
  - Stage 9 was still black at the capture frame. It needs a later shot.
- **Normal game**, all 40 slots of `$0092`, forced at the password hit (`$C2:A9C9`):
  ![Normal stages](img/sb4/maps/normal_stages.png)
  Slots 38 and 39 are the empty final-boss arena (the known filler 5-7/5-8), and no other slot is cut.
- ★ **Records no slot uses.** The slot list (`$C3:5840`) points at 48-byte records from `$C3:58B8`; it skips three.
  `$C3:5EB8` is a copy of the 4-8 boss record. `$C3:5FA8` and `$C3:5FD8`, between 5-4 and 5-5, are two cut World 5
  stages with a layout stream nothing else uses (`$D7:1C45`): a thick ring of blocks around the pillars. Slot 38
  pointed at either (`C358B2A8` or `C358B2D8`, with `C358B35F`) loads and plays it. So World 5 seems to have had seven
  stages, and the filler 5-7 and 5-8 fill the gap. ![5-4, the two cut stages, 5-5](img/sb4/cut_world5.png)
- ★ **A battle record nothing points to.** The battle sets (`$C4:0074`, four of 14 records each, `$C3:62DB-$C3:686E`)
  are followed by one more record at `$C3:686F`: stage 6's background and start positions with its own layout
  (`$D7:5576`) and no gimmicks. Set 0's first entry pointed at it (`C362336F C3623468`) loads it:
  ![Stage 6, and the unreferenced record](img/sb4/unref_battle_C3686F.png)

### ★ Stage records

The `$C3` lists a stage record points to are plain lists, read straight by the code:

- **Hidden items**, at +`$18` of a normal record (48 bytes, table `$C3:5840`) or a battle record (34 bytes).
  `$C4:121D` reads word pairs (cell, item) up to `$FFFF`. Cell `$0044` means a random soft block (16 tries for an
  unused `$CC80` tile, then the fixed cell list `$C4:1327`). The result goes to `$7E:8000`, which `$C1:5997` reads
  when a block burns. An item with bit 15 set appears only in the normal game, and only if neither player has
  `$24` = 2 or `$C0` bit 3 (`$C1:59DB`-`$C1:5A05`). Every list in the game uses cell `$0044`, so every hidden item
  is placed at random.
- **Start positions, normal game**: bytes +`$21`-`$26` as (x, y) cells, drawn at x×16+`$20`, y×16+`$30`
  (`$C2:4116`). The table `$C2:4143` (`23 25 21 21`) picks the byte. Normal stages put player 1 at +`$23` (0,0) and
  player 2 at +`$25` (12,0). Boss stages (x-7, x-8) and all of world 5 (`$0092` ≥ `$20`) use +`$21` (6,8) for both
  players. So +`$23`/+`$25` in those records ((4,8), (8,8)) and +`$21` in normal stages ((0,0)) are never read.
  Static; the 2-player boss start was not played.
- **Battle starts**: +`$1F` points to 8 (x, y) word slots (`$C2:409F`, index = player 0-4). Slots 5-7 are zero.
- **Stage objects**: +`$1B` is a list of (routine, data) 3-byte pairs ending in 0, run at `$C4:0308`. `$C3:0000`
  places special blocks (`$EC40`); `$C3:00D1` places the doors into sub-rooms (cell, room), and the room index
  `$94` picks a record from `$C3:57F8`.
- **Music** is byte +`$15`.

What the lists leave unused (static):

- The room table `$C3:57F8` has 24 entries, but doors lead to rooms 1-9 only. Entry 0 repeats room 1's record
  (`$94` = 0 means no room), and entries 10-23 all point at room 9's record `$C3:6200`. Rooms 3, 6 and 9 hold the
  only big item lists (score items `$13-$19` and power-ups).
- The Maniac table `$C3:57A6` has 16 entries, all pointing at one record, `$C3:57D6`.
- The cut World 5 records have their own item lists: `$C3:5FA8` has 01 04 0E 07 and, normal game only, 0E 07 01 03;
  `$C3:5FD8` has 03 03 01 01 05 05 and 02 0A 09. `$C3:5EB8` has none.
- Item `$11` (`$C1:5CCB`) is the cycling item: every 64 frames it steps through `$C1:5D7D` (01 02 03 04 05 09 0A 0B
  0E). It is used in normal lists.

### Cheat codes (Pro Action Replay)

Each code was checked in Mesen's cheat engine (`tools/sb4/par.lua`) on the unpatched Japanese ROM, and on the
English ROM where marked:

| Code | Effect | Checked | Game Genie (same test) |
|---|---|---|---|
| `7F202D:0C` | battle stages 11 and 12 without the turbo trick | JP: stage select goes from 1 to 12, then 11. EN: `$7F:202D`=12 (stage select not walked) | `DA07-77BD` (`$C4:403D` `LDA #$000A` -> `#$000C`): JP select 1 -> 12 -> 11, EN `$7F:202D`=12 |
| `C2AEE6:7D` + `C2AEE7:16` | password **5757** starts the filler stage 5-7 (index 38) | JP and EN: `$0092`=38, empty arena | `52C3-8F68` `F1C3-8FA8` (the same bytes): JP and EN `$0092`=38 |
| `C2AEE8:E2` + `C2AEE9:16` | password **5858** starts filler 5-8 (index 39) | JP: `$0092`=39 | `34C3-84D8` `F1C3-8408`: JP and EN `$0092`=39 |
| `7E0274:01` | pause without the PAUSE! label | JP and EN | `6DD1-E7D9` (`$C1:076C` `BNE` -> `BRA`): JP and EN |
| `7F202B:0A` / `0B` | stage 11 / 12 at the select: played on the Japanese ROM, Left/Right can't move off it while held | Known | none (no ROM form built) |
| `7E034A:FF` | kick: walking into a bomb sends it sliding | JP: from the password screen into 5-1, the bomb slid 3 cells to a soft block (none without the code); again after a death | none |
| `7E0348:FF` | punch: Y beside a bomb throws it 3 cells, over blocks | JP: 5-1, the bomb flew over the soft block behind it (Y did nothing without the code) | none |
| `7E03D8:FF` | shove: Y lunges into the next cell and knocks a player there back | JP: battle, player 2 in front flashed and was stunned for 15 frames (Y did nothing without the code) | none |
| `7E0343:01` | remote bombs: they wait until B | JP: 5-1, the bomb with an antenna waited 230 frames and went off on B (about 130 frames without the code) | none |
| `7E0343:02` | piercing bombs: the flame goes past a soft block | JP: 5-1 with `7E0344:02` for more fire, the flame went 2 cells past the burning block (stopped at it with `7E0344:02` alone) | none |

The ability codes have no Game Genie form: the ROM tests each flag once for every player, so a patch would give
the ability to the computer players too.

The two filler codes rewrite table slots 38/39, which hold 7777 and 4622. Both are caught as special codes before
the table is searched, so the slots were dead.

No invincibility code: `7E03D2:05` (player 1's extra hits) did not change a random-bot run, and no NODEATH-style
flag exists.

### Unused sounds

- ★ Music requests (`$C3:4A44`, track table `$C0:0739`) come from constants and byte +`$15` of the stage headers
  (`$C3:5840`, the battle groups at `$C4:0074`): every track but 0E, a short jingle of about 2.2 s using samples
  1E-21.
- ★ Effect requests (`$C3:4A7F`) cover 01-04, 07-1E, 20, 22, 24-28 and 2A-30. 06 (a 2 s high sound), 1F (a 4.8 s rumble in waves),
  23 (two low thuds) and 29 (two hits) are never asked for. 05 and 21 were silent, like some used ones; 34 and up hang the
  driver. The English version has the same 22 music call sites.

## ★ Code shared with the other Super Bombermans

Compared statically: listings and raw byte signatures across Super Bomberman 1 (US), 2 (US), 3 (Europe), 4 (Japan)
and 5 (Japan). **I** is byte-identical once code and ROM pointers are set aside, **R** the same code with RAM moved,
**N** an edited copy. The games split into two families: 1, 2 and 4 share the random-number generator, the palette
fader and the X-tap rhythm counter; 3 and 5 are one engine (the decompressor, script VM, pad reader, DMA queue and
password-table walker). 3, 4 and 5 also share the MULTI5 2.10 multitap library, the CPU side of the sound driver
and its SPC code.

| Routine | SB1 | SB2 | SB3 | SB4 | SB5 | |
|---|---|---|---|---|---|---|
| Random numbers (× `$0383`) | `$C6:1F13` | `$C0:0CDF` | | `$C3:54B3` | | R (SB4 N) |
| Random numbers (rotate / EOR) | | | `$C0:0BA8` | | `$C0:1DC4` | R |
| Palette fader | `$C6:2368` | `$CC:E896` | | `$C4:1CBA` | | R |
| X-tap rhythm (7-9-frame gaps, 48 presses) | `$C5:6698` | `$CC:14C0` | | `$C3:C83C` | | N |
| Collision box test | `$C6:3C52` | `$CC:DFAB` | | | | I |
| MULTI5 multitap library | `$C4:0000` (2.00) | `$C0:1783` (2.00) | `$C0:F3DF` | `$C0:FBC3` | `$C0:F1C3` | 3-5 I (2.10) |
| Password-table walker | | | `$C2:69C9` | | `$C5:6836` | R |
| Decompressor (256-byte ring) | | | `$C0:25B1` | | `$C0:1CB0` | R |
| Pad reader | | | `$C0:0070` | | `$C0:0A32` | R |
| NMI PPU register writer | | | `$C0:F2A0` | | `$C0:F5E7` | I |
| Script VM op handlers | | | `$C2:0CC5` | | `$C2:1CE9` | I |
| SPC sound driver | | | 1.16 `$D6:E249` | 2.28 `$DE:744D` | 2.32 `$DF:2319` | SB3's driver bytes reappear in 4 and 5 |

No password code is shared between any two games; the five schemes differ. 5656 is a code in all five, with a
different effect in each.

In this game:

- ★ The unused Power Bomb icon (`$D1:C558`) is byte-identical to Super Bomberman 2's item tiles at `$C8:0542`.

## Title logo

`img/logos/sb4_jp.png` (249×118, 25 colours, transparent) is BG1 of the title screen rebuilt from VRAM and
CGRAM dumped in Mesen (mode 1, 16×16 tiles, map `$4000`/chr `$0000` word addresses) with
`tools/sb4/bgrender.py`, cropped to the logo; the bombermen and villain silhouettes are sprites and are not in it.
