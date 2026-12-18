# Super Bomberman 5 (SNES, Japan): passwords and secrets

Everything here comes from the ROM, read with `tools/disasm.py` (HiROM; coverage from Mesen 2 code/data
logs via `tools/cdl2entries.py --hirom`) and `tools/lin65.py`, and was checked in Mesen 2 headless
(`tools/sb5/run.sh`, helpers in `tools/sb5/lib.lua`). Codes were injected into the entry buffers and
confirmed, and a sample of each kind was also typed with real button presses. Two ROMs:

- **retail**: `Super Bomberman 5 (Japan).sfc` (MD5 `3103de24bd9b46aad3e211574e5a0621`), header title `SUPER BOMBERMAN 5`.
- **Caravan**: `Super Bomberman 5 (Japan) (Caravan Event Ban).sfc` (MD5 `772ca292857d5bcf1f8776009fa1d280`), header title `SUPER BOMBERMAN 5G`.
  Its RAM layout matches the published addresses for the gold cartridge (`$627D` for retail `$625F`).

Prior art: GameFAQs and other published notes (`res/`). Marks: ★ **New** = in neither; **Fixed** = posted wrong;
**Known** = posted and confirmed. Codecs: `tools/sb5/password.py` and `tools/sb5/password.mjs`;
every code is listed in `sb5_codes.json`.

There are **no Normal Mode progress passwords**. Normal Mode saves to three battery files (ファイル1-3;
the menu is さいしょから "from the start", つづきから "continue", ファイルをけす "erase file").

## RAM and SRAM map (retail; Caravan in brackets where it moves)

| Address | Meaning |
|---|---|
| `$7E:6241-6244` | option password digits, 0-9 each |
| `$7E:6245` | number of battle stages: 10, or 13 with stages 11-13 unlocked |
| `$7E:6246` | battle layout code: 0 normal, 1 = 4622, 2 = 0413, 3 = 0926 |
| `$7E:6247` | COM levels on offer: 3 (よわい/ふつう/つよい, weak/normal/strong), 4 adds スーパー (super) |
| `$7E:6248` | scene to run after the password screen: 2 back to options, 3 Normal menu, 4 Battle menu, `$67` boss rush, `$AA`/`$AB` good/bad ending, `$AC`-`$AE` debug rooms |
| `$7E:1031` | scene / room being started; `$102F` is its copy for the running room (`$C5:3BFF`). Scenes index the script table at `$C6:0000` (3-byte pointers) |
| `$7E:15D2`/`$15EA` | player speed, 16-bit (`$00E0` normal start, `$0200` full power) |
| `$7E:4ED5` | player item bits: 0x01 remote control (fuse `$FF`, `$C4:3059`), 0x02 kick, 0x04 power glove; 0x10 pierce, 0x20 land mine (fuse `$FE`), 0x40 the fourth bomb type (fuse +30, by elimination homing); the bomb types are exclusive (`$C5:438C`) |
| `$7E:6253` [`$6271`] | invincibility (no password sets it; see "Cut passwords") |
| `$7E:6254` [`$6272`] | boss rush / battle: start fully powered |
| `$7E:6273` [`$6291`] | every option code ever entered (bits as in the table below), saved to SRAM `$1E8` |
| `$7E:6274` [`$6292`] | codes active this session: bit 0x80 = boss rush or ending (blocks saving, `$C0:48D6`), 0x40 = 5656, 0x08 = 2657 |
| `$7E:6293` | Caravan only: 4737 flag |
| `$7E:62DE-62F1` [`$62FD-`] | character being edited: body, color, name (6 bytes), bomb, fire, speed, 9 item flags |
| `$7E:62F2-62F7` [`$6311-`] | character password entry buffer, one symbol value per byte |
| `$7E:62F8` [`$6317`] | set to 1 when a character password loads |
| `$7E:624F-6252` | character password work bytes (the 30 bits) |
| SRAM `$1E8` | code history (`$6273`) |
| SRAM `$1E9` | Gold Bomberman unlocked |
| SRAM `$1EA` | battle stages 11-13 unlocked (`$FF`) |

The menus run on a bytecode script interpreter (`$C2:03xx`, script pointer in `$0A`/`$0D`). Opcode
`FF nn` calls native routine `nn-1` from the table at `$C2:0650` (3-byte pointers). Results go back
to the script in `$0373`.

## Option passwords (オプション > PASSWORD)

Up/down change a digit, left/right move, A enters. `$C5:651B` sets the default scene (2 = back), then
`$C5:6836` walks the table at **`$C5:6875`**. Each entry is 4 digit bytes plus a 2-byte handler address,
called with `JSR ($6879,X)`. A first byte of `$0A` ends the table. Most handlers call `$C5:6909`, which
ORs the code's bit into `$6273` (masked to 7 bits) and into `$6274` (after clearing bits 0x08, 0x40 and
0x80, so 2657, 5656 and the ending codes cancel each other), then saves `$6273` to SRAM (`$C0:4858`).

| Code | Handler | Bit | Effect | Status |
|---|---|---|---|---|
| 4622 | `$C5:68C4` | 0x01 | `$6246=1`, Battle menu: start positions closer to the centre | Known |
| 0413 | `$C5:68CA` | 0x02 | `$6246=2`, Battle menu: different hard-block/item layout | Known |
| 0926 | `$C5:68D0` | 0x04 | `$6246=3`, Battle menu: start positions moved in, less open space | **Fixed**: it does not unlock Gold Bomberman |
| 2657 | `$C5:6928` | 0x08 | Normal menu; stage starts fully powered (`$C4:2926`): 8 bombs (`$4EBD`), 8 fire (`$17CA`), speed `$0200` (`$15EA`:`$15D2`), and `$4ED5`=7 = remote control + kick + power glove. Round 1 read `$4ED5`=7 as "speed 7"; it is the item bitfield (see below). In play (A drops a bomb), a 2657 bomb's fuse `$0E40` stays `$FF` for 300 frames and B sets it off; without the code the fuse counts down from `$82`. Kick and glove: RAM bits only, not tried in play | Known |
| 3879 | `$C5:695E` | (0x80) | boss rush: mode `$67`, `$6254=0`, straight into a boss arena | Known |
| 1103 | `$C5:68E0` | 0x10 | `$6247=4`, Battle menu: COM LEVEL gains スーパー (super). Bit 0x10 of SRAM `$1E8` brings it back at every boot (`$C0:486D`), so it only needs entering once | Known |
| 0110 | `$C5:6997` | 0x20 | Battle menu: every soft block holds a power-up | Known |
| 5656 | `$C5:69A9` | 0x40 | Normal menu: 9 lives, 8:00 stage timer (`$C5:03A9` picks 8 or 3 minutes) | Known |
| 1999 | `$C5:68F1` | 0x80 | mode `$AA`, the good ending | Known |
| 0803 | `$C5:68FD` | 0x80 | mode `$AB`, the bad ending | Known |

These 10 are the whole retail table. All 10 were injected in Mesen and each scene and RAM flag
checked. 5656 was also typed with real presses.

![4622 typed, the battle starting](img/sb5/battle_4622.png)
![0926 typed, the battle starting](img/sb5/battle_0926.png)
![1103: COM LEVEL goes past つよい (strong) to スーパー (super)](img/sb5/com_level_super_1103.png)

### The Caravan table: 0719 and 4737 are Caravan-only

The Caravan ROM's table is at `$C5:688D`: the same 10 codes plus two more. GameFAQs lists these two as
"lost passwords". **The retail ROM rejects both** (Mesen: scene stays 2).

| Code | Handler | Effect | Status |
|---|---|---|---|
| 0719 | `$C5:69BB` | 3879 with `$6272=1`: boss rush starting with 8 bombs, 8 fire, speed and items (Mesen: `$17CA`=8, `$4EBD`=8, `$15EA`=2) | Known, Caravan only (new detail) |
| 4737 | `$C5:6A08` | `$6293=1`. At each battle start `$C5:0DE1` sets `$6272=1` (unless `$627C`=2), and every player starts fully powered (`$C4:2908`, `$C4:2A22`) | **Fixed**: GameFAQs says "many power-ups every 10 seconds". The code only gives full starting power, and a 2-minute match in Mesen showed nothing else; `$6272`/`$6293` have no other readers |

★ **New: the retail ROM still has 0719's effect.** `$C4:2906` gives players 8 bombs/8 fire/speed 7
when `$6254`≠0, but retail 3879 always stores 0. Forcing `$6254=1` as players spawn in a 3879 boss rush
gave 8 bombs, 8 fire and `$4ED5`=7 (remote, kick, glove) in Mesen. PAR-style `7E6254:01` alone is too late, because 3879 builds the players straight
away (`$C4:286F`).

### ★ New: cut passwords (orphaned handlers)

Between the live handlers, the retail ROM has eight more that nothing in the table (or anywhere else)
points to. They look like passwords that were removed. Each was run in Mesen by forcing its scene
after a valid code:

| Handler | Does | Result in Mesen |
|---|---|---|
| `$C5:6951` | `$6253=1`, back to options | **invincibility**: `$C4:2D2B` skips the hit timer and sets the blink flag while `$6253`≠0. With it held at 1, Bomberman sat in his own blast and lived (below). The known debug-menu text includes MUTEKI (無敵, invincible) |
| `$C5:698D` | `$6255=1`, back to options | `$6255` is never read: dead |
| `$C5:6934` | 2657's bit 0x08, then scene = A, also stored to `$1D1F`/`$4D63`/`$4D65` (`$0D` for scenes ≥ `$AE`) | entry with no caller; `$C5:698D` jumps into its tail |
| `$C5:69B5` | scene 8 | the GAME OVER / CONTINUE screen |
| `$C5:69BC` | scene 9 | the end-of-game certificate (認定状) |
| `$C5:69C3` | `$35C4`=`$102F`, scene `$0A` | the DRAW GAME screen |
| `$C5:69D1` | scene `$A8` | the Bowling Bomber bonus game |
| `$C5:69D8` | scene 1 | reboot to the Hudson logo |

The Caravan ROM has the same set (`$C5:6958`-`$C5:6A38`).

![Own bomb without and with $6253 (bottom row: invincible)](img/sb5/orphan_6253_invincible.png)
![Scene 9 (certificate) and scene $A8 (Bowling Bomber), reached only through the orphaned handlers](img/sb5/orphan_modes_09_A8.png)

## Config Battle character passwords

Battle > コンフィグバトルモード (Config Battle) > コンフィグさくせい (make a config) > データロード (data
load) > パスワードロード (password load). Code: `$C5:6530` decodes (`$C5:654F` unpack, `$C5:671B`
checksum, `$C5:6789` fields), `$C5:6545` encodes. They are script natives 91 and 92.

- **32 symbols**, 5 bits each, value order `0123456789ABCDEFGHJKLMNPQRTUVWXY`. The grid shows
  `ABCDEFGHJKLMN` / `PQRTUVWXY` / `1234567890 もどる(back) 決定(OK)`: there is **no I, O, S or Z**.
- The 6 symbols are packed LSB first into 30 bits (symbol *i* at bit 5*i*), the 4 bytes are each XORed
  with **`$CB`**, and the result is read as a 32-bit little-endian value *v*:

| Bits of *v* | Field | RAM | Editor range | Shown as |
|---|---|---|---|---|
| 0-3 | body | `$62DE` | 0-8 | see below |
| 4-6 | color | `$62DF` | 0-5 | white, black, red, blue, green, yellow |
| 7-9 | bomb | `$62E6` | 0-7 | value+1 |
| 10-13 | fire | `$62E7` | 0-6 | value+2 |
| 14-16 | speed | `$62E8` | 0-7 | value+1 |
| 17-25 | items 0-8 | `$62E9-$62F1` | any | Remote control, Pierce bomb, Land mine, Homing bomb, Bomb pass, Soft-block pass, Power glove, Kick, Punch (round 2: item 0 is the remote control, because it sets `$4ED5` bit 0x01, the never-expiring fuse, and GameFAQs lists a remote for U04GJL; item 3 sets bit 0x40, the fourth bomb type, named homing after the debug menu's BOM HOMI. The order matches the editor's icon row) |
| 26-29 | checksum | | | sum of every 4-bit nibble of the 26 data bits (bytes 0-2 and bits 0-1 of byte 3), mod 16 (`$C5:6759`) |

- Bodies: 0 Bomberman, 1 Bomber Woof, 2 Dave Bomber, 3 Gary Bomber, 4 Pirate Bomber, 5 Muscle Bomber,
  6 Iron Mask Bomber, 7 Baron Bombano, 8 Plunder Bomber (GameFAQs' names); **9 Subordinate Bomber**.
  The editor cycles bodies 0-8 and colors 0-5 (Mesen: `$62DE` wraps 8→0, `$62DF` 5→0).
- **Only the checksum is checked.** Any body 0-15, color 0-7 and fire 0-15 loads. The name isn't in the
  password; the game gives a default (`$C2:1955`). One game state has exactly one code.
- Out-of-range values, all loaded in Mesen: color 7 is the boss palette (the known "Boss palette" PAR
  code). Its color name reads past the end of the name table and fills the editor with junk kana. Color 6
  is the burnt palette. Fire above 6 shows junk digits. Body 9 has no portrait (a red Bomberman in the
  editor, a red X in the select list) and no icon, so it uses Pirate Bomber's in matches.

Why Subordinate Bomber (body 9) breaks things: the editor only offers bodies 0-8, so the game's
per-body art and sound (portrait, select icon, victory voice) were never finished for index 9. In
Mesen his editor portrait is a stand-in red Bomberman. The usual explanation blames the freeze when he wins a single
match on the missing voice clip.

**Confirmed in Mesen (round 2):** a Battle Royal single match with BATTLE set to 1, P1 set to body 9
(`$625F`=`$0A`; the in-match body `$16C2` is then 9), the other four killed by bombs placed on their
tiles (P1 kept alive by forcing `$6253` only for P1 at the hit check `$C4:2D2B`). The VICTORY screen
(scene 5) appears and then freezes for good: the same frame for 30+ seconds, with the CPU looping at
`$C0:0E82`-`$C0:0E8E`, waiting for the sound CPU to echo a command on `$2140`. The same run with body 0
goes on to Bowling Bomber (`$A8`) and back to the Battle menu.

**Cause: the victory voice table has only 9 entries.** The victory script at `$C6:7963` reads the
winner's character (`$625F`,X − 1) and looks up the voice in a byte table at `$C6:74D1`: `05 06 07 08
09 0A 0B 0C 0D` for bodies 0-8. Body 9 reads the next byte, `$EF` (part of the following script),
and plays "voice" `$EF` (sound call `$03EF`, `$C0:0D5F`). Its entry in the voice-pointer table
`$80:8765` is junk (`$0010`), so the sample upload that follows sends the sound driver garbage, and
the next sound command (`$0247`) is never acknowledged. So the usual explanation is right: it's the missing victory
voice. The two 9-entry animation tables suggested last round (`$C5:12FE`, `$C2:1470`) are not the cause.

![Battle VICTORY with body 0 (left) and Subordinate Bomber (middle, and right 30 s later, frozen)](img/sb5/subordinate_victory_freeze.png)

![KR3MT9 (boss palette, junk color name) and 23D830 (body 9, red Bomberman stand-in portrait)](img/sb5/charpw_boss_palette_KR3MT9.png)
![23D830](img/sb5/charpw_subordinate_23D830.png)

### Fuzz check against the real decoder

815 codes went through the real entry screen in Mesen (`tools/sb5/fuzz.sh`): 400 random strings,
every one-symbol change of D24GJN (186), and 228 encoded codes covering every body 0-15 × color 0-7
plus random fields. Each was injected into the buffer at a savestate and then OK pressed. **Retail:
261 accepted, 554 rejected, 0 disagreements** with `password.py`/`password.mjs`, including every decoded
field of the accepted ones. **Caravan** (buffer `$6311`, fields `$62FD`), the same 815 cases: **261 accepted, 554 rejected, 0 disagreements**. Four codes (U04GJL, KR3MT9, 23D830, 2YLPVD) were
also typed with real presses (`tools/sb5/typecode.lua`); all loaded with the expected fields. All 20
typeable codes posted on GameFAQs and elsewhere went through the real decoder too (`CASES=... fuzz.sh`). Every
one loaded, with the fields in the table below. The JS
and Python codecs agree on all 815 and round-trip 4,096 field sets (`tools/sb5/test.mjs`).

### GameFAQs codes, checked

| Posted | Result | Decodes to |
|---|---|---|
| D24GJN W04VJ4 D344J6 W24G0N W24LKN W04V0T W1440E D24L1A (Alchav, no effects given) | all OK | Iron Mask Bomber with full stats (8 bombs, fire 8, speed 8) and five items each; see `sb5_codes.json` |
| JWLPVP | OK | Subordinate Bomber, boss palette, 1 bomb, fire 8, speed 1, no items |
| KR3MT9 QM3PDF RMHPCN TDK4VU VM6NVQ WM6XC5 YH1PLQ | OK | the posted bosses, boss palette |
| UO4GJL (Gold Bomberman) | **Fixed**: the letter O can't be typed (no O on the grid) | `U04GJL`, with a zero. It's a yellow Bomberman with full stats plus Remote control, Bomb pass, Soft-block pass, Power glove and Punch. It is not the real Gold Bomberman, who isn't a config character |
| XROPLG (Muscle Bomber) | **Fixed**: same letter-O typo | `XR0PLG` |
| 23D830 | OK | Subordinate Bomber, red, all stats past max (fire 15 = junk digits), all 9 items |
| 2YLPVD | OK | Subordinate Bomber, red, 1 bomb, fire 8, speed 1 |

The published editor PAR codes (`7E62FD`, `7E62FE`) are the Caravan/gold addresses. Retail's are `7E62DE`
(body) and `7E62DF` (color) (**Fixed**).

## Gold Bomberman (100% completion)

The certificate after the ending (認定状: "your stage clear rate is N%, so we certify you as ...")
computes the clear rate into `$103C`. At `$C6:E081` the script compares it with 100 and, if it matches,
calls native 67 (`$C0:4880`), which writes 1 to SRAM `$1E9`. At the battle character select, native
68 (`$C0:4893`) reads `$1E9`, and Gold Bomberman takes the place of the random-pick X. Both halves were
checked in Mesen: forcing `$103C`=100 at that compare wrote SRAM `$1E9`=1, and setting `$1E9`=1 put
Gold on the select screen. No password sets `$1E9`. GameFAQs' "0926 unlocks Gold Bomberman" is wrong, though the
two meet on one screen: the 100% clear that unlocks Gold also shows 0926 (below).

★ **The 100% password screen.** When the clear rate is 100, the certificate script first calls a screen of its
own (`$C6:DCFA`, op 24 at `$C6:E0A8`): "You deserve a reward for reaching 100% completion. It's a secret password!"
and **0926**. On that first 100% (`$6258` = 0) the script sets `$6258` and native 4F (`$C0:499C`) clears all 100
progress flags (`$10`-`$73` of the bit array at `$7E:2900`), so the file starts over; reaching 100% again shows
"200%" and "two secret passwords": **4622** and **0413**. All three are the battle-layout option passwords. A
then goes on to the normal certificate. Seen in BizHawk on the Japanese and English ROMs with the progress flags
(and `$6258` for the second screen) set in memory, then GAME OVER and END; that normal play sets all 100 flags is
read from the ROM.
![The 100% screen with 0926, and the 200% screen with 4622 and 0413, Japan and English](img/sb5/password_100pct.png)

![Gold Bomberman in the bottom-right slot once SRAM $1E9 is set](img/sb5/gold_bomberman_select.png)

## Battle stages 11-13 (Super Joycard)

A title-screen task (`$C1:75F1` spawns `$C1:75F9`) watches newly pressed buttons on all five pads
(`$36-$3A`, `$C1:7677`) for X. Every frame adds to a counter (`$0C87/$0CAF`). Every frame with a new X
press adds to `$0CD7`. A run of 16 frames without one starts over. At 360 frames (6 s) the unlock
happens if `($0CD7-7) & $F0 = $20`, i.e. **39-54 X presses in 6 seconds** (6.5-9 Hz). Then a sound
plays and `$C0:489C` sets `$6245`=13 and SRAM `$1EA`=`$FF`; at boot `$C0:48B5` picks 13 or 10 stages from
it. A Super Joycard's turbo held on X makes this pulse rate. Tested in Mesen: 4 frames on/4 off and 3/5
and 1/7 unlock; 2/2, 1/1, 4/10, 6/6, 8/8 and plain holding don't. (Known: GameFAQs and others. The exact
window is new.)

**Caravan:** `$C1:75F1` is `JSL $C0:48A2`, the unlock itself. The stages are on from the first boot
(Mesen: `$6245`=13 with blank SRAM).

## Endings and zone routing

### How rooms are linked

Every scene/room has a script; scene *n* runs entry *n*−1 of the 3-byte pointer table at `$C6:0000`
(checked in Mesen: scene `$0D` runs `$C6:1ADB`, `$6F` runs `$C7:26B8`). Rooms `$0D`-`$66` are stages
1-1 … 5-30, `$67`-`$70` bosses 1-10, `$71`-`$73` the three bonus rooms, `$74`+ battle stages, `$A8`
Bowling Bomber, `$AA`/`$AB` the endings, `$AC`-`$AE` the debug rooms. Stage names come from the word
table at `$80:8A8A` (zone×1000 + stage, or the boss number). A room's script is a set of event
handlers. Each exit is a warp: `11 <dest+3> x y` places it (`$C2:0C38`; it looks lit if that room's
clear flag, room+3, is already set, `$C5:3D19`), and its handler runs `0F <dest>` (`$C2:0C20`, start
room *dest*), sometimes after `05`/`06` (set/clear flag in `$7E:2900`, which picks a boss-room variant).
`tools/sb5/scripts.py rom routes` lists every room's exits.

The stage-clear trigger is `$1D50`, the enemies left: each enemy death decrements it (`$C4:3DB3`) and
at 0 `$C5:3B4E` posts event `$0D`, which opens the warps. Bosses 1-8 die the same way (event `$0D`, below); the
final boss rooms get event `$1B` when the last form dies (`$C3:438D`, `$C1:16A9`).

### Verified in Mesen

- **4-14 and 4-15 lead to boss 8 (room `$6E`).** Loaded each room through `$6248`, killed all
  enemies (moved them onto P1's blast through the actor arrays `$182A`/`$1872`/`$16AA`, X = 5…), and
  walked P1 to the exit with real presses (bombing soft blocks on the way). Walking to (11,10) in 4-14
  and to (7,5) in 4-15 both started room `$6E`.
- **5-27 leads to boss 10 (room `$70`).** Same method, exit (7,11).
- **Boss 9 (room `$6F`) → good ending `$AA`; boss 10 (room `$70`) → bad ending `$AB`.** In each boss
  room, the main script task was sent to its event-`$1B` handler (`$C7:2760` for `$6F`, `$C7:2879` for
  `$70`), which is what the game does when the boss dies. `$6F` then played `$AA` (the 1999 sequence:
  the bubble scene, then the staff roll over boss arenas `$67`, `$68`…), and `$70` played `$AB` (the
  0803 space scene). The scripts end in `0F AA` (`$C7:27D7`) and `0F AB` (`$C7:28DA`).
- **All ten bosses killed** (password 2657, room set through `$6248` with the room-variant flag the stage exit would
  set; P1's HP `$1662` held; hits forced at the fire checks `$C4:2CFB`, `$C0:2DF4`, `$C1:192B`, `$C3:49EC`). The
  coverage never damaged a boss: its invincibility flag `$6253` also stops every bomber's HP from dropping
  (`$C4:2D2B`).
  - Bosses 1-8 are bombers in actor slot 2, run by the player code: HP `$1662,X` from the type table `$C0:B9D4`
    (`$C4:3D07`; types 1-9: 1, 3, 2, 3, 5, 4, 3, 3, 1, dying at one hit more); hit `$C4:2D3B`, death
    `$C4:2D50` → `$C4:3D9F` (points from `$C4:B9C0`, `$1D50` down, so event `$0D` opens the warps). Room `$6A` has two,
    type 9 dying first. The warp leads straight to the next zone's first stage and its ZONE card: no map, no scene.
  - The final boss: the mech (HP 5, `$C0:23AD`, hit `$C0:2DFB`, death `$C0:2E11`), then the mech without its shell
    (HP 5, `$C1:0D8D`-`$C1:1A00`). In `$70` its death ends the fight (`$C1:16A9` → bad ending). In `$6F` a third form
    follows, the pilot beamed down on foot (`$C3:3CAC`-`$C3:43A7`, death `$C3:4244` → `$C3:4377`, `$1B` at
    `$C3:438D`) → good ending, through the staff roll to END (held over 15,000 frames without input).
  - About 9,200 bytes of code ran for the first time. No unused attack, phase or text turned up; still unrun near the
    final boss are the mech's two other death exits (`$1FBD` = 0 / 2: `$C0:29A3`, `$C0:2A79`) and `$C1:20AF`,
    `$C1:2263`, `$C1:24C1`.
  ![Bosses 1-8 dying and the stage after each; the mech, its second form, the pilot, the good ending, the staff roll, END, the bad route](img/sb5/boss_kills.png)

### Which route gives which ending (from the exit graph)

Zone 4 has three bosses, and each one opens a different part of zone 5:

| Zone-4 boss (room) | Reached from | Opens zone 5 at | Final boss reachable | Ending |
|---|---|---|---|---|
| boss 6 (`$6C`) | 4-8, 4-9, 4-10 | 5-1, 5-2, 5-3 | boss 9 (via 5-10 → 5-16/5-18 → 5-24/5-25/5-26) | **good** |
| boss 7 (`$6D`) | 4-11, 4-12, 4-13 | 5-4, 5-5, 5-6 | boss 10 (via 5-19/5-20/5-21 → 5-27/5-28) | bad |
| boss 8 (`$6E`) | 4-14, 4-15 | 5-7, 5-8 | boss 10 (via 5-15/5-22 → 5-29/5-30) | bad |

So **the ending is decided by which zone-4 boss you beat**: only boss 6's half of zone 5 contains the
exits to boss 9. Inside zone 5 the halves don't connect (checked over the whole exit graph by
`scripts.py routes`, which prints the reachability). GameFAQs' "fight boss 4-F to enter zone 5a" is
**right in substance** if "4-F" is boss 6 (`$6C`). The stage names don't give zone-4 bosses a
letter, so I can't confirm which boss the poster meant. The route rows other than 4-14/4-15 → `$6E`
and 5-27 → `$70` come from the scripts and were not walked.

## Debug menu and debug rooms

### The debug menu text (★ New: decoded)

The known text at file `0x11EEFA` is message `$F1` of text table 6. The text drawer (`$C0:0000`-`$C0:0134`)
takes a table number (`$0340`) and a message number; table 6's base is in the 3-byte list at
`$80:8000`, and its 16-bit pointers start at `$D1:A000`, so message `$F1` starts at `$D1:EEF3` (file
`0x11EEF3`). A message is one or more windows: `w h x y attr`, then `w×h` tile bytes, plus a second
`w×h` layer of tile high bytes when `attr` is 0. Both layers go through the decompressor at
`$C0:1CB0`/`$C0:1D45`: a control byte gives a count `(c & 31) + 1` and a mode `c >> 5` (0 literal
bytes, 1 previous byte + 1, 2-7 copy from 1, 2, 4, 16, 32 or 64 bytes back). That is why the raw
bytes look like broken words. `tools/sb5/textwin.py` decodes any message (`textwin.py rom 6 F1`).

Message `$F1` is a 14×11 window (high byte `$21` on every tile: priority, palette 0, tile `$100`+ASCII):

```
>REST SET XXX
 TIME SET XXX
 POWERMAX OFF
 NON MOVE OFF
 BOM MINE OFF
 BOM PENE OFF
 BOM REMO OFF
 BOM HOMI OFF
 MUTEKI   OFF
 WARP     OFF
          OK?
```

Messages `$F2`-`$F5` are the 4×1 value fields pasted over the right column: `MAX`, `XXX`, `ON ` and
`OFF`. Table 6 ends at `$F5`, so the debug menu is its last group. Read as names only: REST = lives,
TIME = stage timer, POWERMAX = full power, NON MOVE = enemies frozen, BOM MINE/PENE/REMO/HOMI = land
mine, pierce, remote and homing bombs (they match the four exclusive bomb-type bits of `$4ED5`),
MUTEKI = invincible (the cut `$6253` code above), WARP = room warp. No code that applies them was found.

**Nothing draws it.** The native `FF 8D F1 06` at `$C6:72BB` and `$C6:F13F` looks like it should, but the drawer
argument is the message number + 1 (see "Text" below), so both draw message `$F0`, and `$F0` is the **END picture
of the two endings**: `$C6:F13F` is inside the good ending's script (scene `$AA`) and `$C6:72BB` inside the bad
ending's (scene `$AB`). A message trace in BizHawk marks `$F0` at frame 11,080 of the good ending and frame 6,858 of
the bad one, with END on screen in mode 7, zooming and turning; the loop at `$C6:F181`-`$C6:F1A5` is that zoom. No
script or code gives the argument `$F2`. ★ The menu's font does exist: graphics group 6, set 3 (table entry
`$C5:E51D`, compressed at `$C0:7530`, 112 2bpp tiles loaded to VRAM `$5800`) is an ASCII font, tile number = code,
with extra digits, H, M, P and hex 0-F. With the text layer's tiles based at `$5000`, `$5800` is tile `$100`, just
where the menu's `$100`+ASCII tiles expect it. Nothing found loads it: the only code that picks group 6
(`$C5:13DC`) and the three scripts that do load sets 1 and 2, and it was absent from VRAM in the debug rooms and
stage 1-1. Rendered offline below, in placeholder colours.
![The debug menu's font (set 6/3) and the menu text drawn with it, offline](img/sb5/debug_menu_font.png) `$F1`-`$F5` simply follow the END picture at the end of
the table.

### Debug rooms `$AC`-`$AE` (Known; ★ New: a patch and the scene variable)

They are plain scenes. The password screen's scene variable `$6248` is copied to `$1031` and run, so
any value works. A sweep of every scene `$00`-`$B2` through `$6248` showed `$A0`-`$A7` (battle stages 12 and 13, see "Maps"; round 2 called them boss arenas, **fixed**),
`$A8` Bowling Bomber, `$A9`-`$AB` the ending scenes, and:

| Scene | Script | Known name | Seen in Mesen |
|---|---|---|---|
| `$AC` | `$C7:170D` | Battle test | Zone 3 mine-cart cave layout, only the player, 2:00 timer |
| `$AD` | `$C6:0309` | Single-player level test | battle stage 1 layout, Normal HUD, two enemies, soft blocks |
| `$AE` | `$C6:03B8` (the last entry; `$AF` would read `$FFFFFF`) | Single-player enemy test | one enemy, broken HUD; black screen about 10 s later |

★ **New: scene `$0C` is a debug stage select** (`$C6:E4DF`/`$C6:E503`). It shows a stage number in the
stage-name form (1001 = 1-1) on a blank screen: R +1, L +10, Select+R -1, Select+L -10, Start runs that room.
Nothing in the game starts it (the writers of `$1031`, `$35C4`, `$1046`, `$1038` and `$6248` were all checked); the
`$6248` sweep above ran it but showed only the blank screen. PAR `7E6248:0C` plus an option password reaches it
(played with 5656: R twice, Start, stage 1-3). The same code works on English and Caravan (`$C6:E52C`), played.

![7E6248:0C and 5656: the debug stage select, R twice, Start](img/sb5/cheat_7e6248_0c.png)

Scenes `$AF` and up are past the table (junk). **Patch:** `patches/sb5_debug_rooms.ips` (retail;
built and self-checked by `tools/sb5/make_ips.py`) adds three option passwords: **0172 → `$AC`,
0173 → `$AD`, 0174 → `$AE`**. It copies the 10-entry table from `$C5:6875` to free space at
`$C5:6FA0`, adds the three entries and their handlers (`$C5:6FF0`; like the ending codes they set
bit 0x80, so nothing is saved), and repoints the five table operands of the walker at `$C5:6836`.
All three were typed with real presses on the patched ROM and reached their scenes; 4622 and 1999
still work. Without a patch, PAR `7E6248:AC` (or `AD`/`AE`) held while entering any valid option
code does the same (tested by writing `$6248` after the 4622 handler).

![Debug rooms $AC, $AD and $AE via the patch (codes 0172, 0173, 0174)](img/sb5/debug_rooms_AC_AD_AE.png)

## Entering a password

### Option screen (4 digits)

- The digits start at **0000** on the first visit after power-on (RAM clear), with the star cursor on
  the first digit. Leaving and coming back keeps the last digits typed; the cursor goes back to digit 1.
- Up adds 1, down subtracts 1, and both **wrap** (9 → 0, 0 → 9).
- Left/right move the cursor and **wrap** between digit 4 and digit 1. There are four positions only
  (no OK box).
- A checks the code at once from any position. A wrong code just stays on the screen (no message);
  B leaves to the title.

### Config Battle grid (6 symbols)

The grid is `ABCDEFGHJKLMN` / `PQRTUVWXY` / `1234567890` + もどる (back) + 決定 (OK). Cursor row
`$1032`, column `$1033`, next entry slot `$1040`.

- The cursor starts on **A**, entry slot 1. The entry shows `000000`: empty slots hold symbol 0, so a
  short code is padded with zeros.
- A (or Start) types the symbol under the cursor and moves to the next slot. **After the sixth symbol
  the slot stays on the last one**: further symbols overwrite symbol 6. The cursor doesn't jump to 決定.
- もどる moves the slot back one (it doesn't clear the symbol); B leaves the screen.
- Left/right **wrap** within a row (A ↔ N, P ↔ Y, 1 ↔ 決定). The bottom row has a gap: columns 0-9 are
  the digits, column 10 is empty and skipped, 11 is もどる and 12 is 決定.
- Up/down **keep the column** and wrap top ↔ bottom; a row with no key in that column is skipped
  (from N, down goes straight to 決定; from 0, up goes to K). On L (column 10), up/down do nothing.

All of the above was checked in Mesen by pressing the buttons and reading `$6241-$6244`, the cursor
bytes and the entry buffer.

## Unused graphics sets

Graphics are loaded as numbered sets by `$C0:1B04` (group in `$0AE7`). Each group's table is pointed
to from `$C0:1C96` (bank `$85`): 8 bytes per set, VRAM address, size, 24-bit source, and flags (bit 7 =
raw copy, otherwise the same decompressor as the text). `tools/sb5/gfxsets.py` walks the five groups
(291 sets) and flags every set whose source bytes the Mesen code/data log never touched, then renders
it as greyscale 4bpp tiles to `docs/img/sb5/unused/` (file name = group, set, source address).

The log is the cumulative one from all this project's Mesen runs: every scene `$00`-`$B2` started
for 250-400 frames, boot, title, options, both password screens, Battle menus and a match, the Config
editor, rooms in zones 4 and 5, the boss rooms, both endings and the debug rooms. **61 sets were never
read**, plus set 6/3 (the debug menu's font), whose first byte is marked only because the set before it ends there. That is "not reached in our runs", not proof of being unused: the zone maps between stages,
most cutscenes and most of the staff roll were never played, and sets in formats other than 4bpp
(flags `$02`/`$03`/`$05`) render scrambled here.

| Set (group/number) | Source (file) | What it looks like | Status |
|---|---|---|---|
| 3/10 | `$D3:9915` (0x139915) | The *Super Bomberman 3* logo ("…BER 3") with a plus sign | **Known** ("Super Bomberman 3 Logo") |
| 3/11 | `$D3:A7AC` (0x13A7AC) | A font sheet: katakana, big digits 1-12, ∞, MAN / COM / OFF, 1 2 5P 3 4, COMMAND, OK? | New, unconfirmed: looks like an older battle-setup font; not reached |
| 3/17, 3/18, 3/19 | `$D3:E50E`, `$D3:F0D7`, `$D4:081C` | Zone-map islands (prehistoric, city, machine) | not reached (zone maps weren't run) |
| 0/8, 0/11-0/15, 0/17, 0/18 | `$C8:0400`-`$C9:3400` (raw) | Character sprite sheets (Bomberman and the bosses in story poses) | not reached (cutscenes) |
| 0/22, 0/26, 0/29, 0/30, 0/32 | `$C9:A000`-`$CA:9000` (raw) | Large character sprites | not reached |
| the rest (36 sets, mostly groups 3 and 4) | see `unused/` | stage-piece and effect tiles; many are non-4bpp formats | not reached |

The other known graphics (the scrawled digits in VRAM, the Warooi frames) sit inside sets that are
loaded, so a set-level sweep can't flag them. A per-tile sweep would need VRAM-read logging, which
Mesen's code/data log doesn't record.

![Set 3/10: the Super Bomberman 3 logo and the plus sign (greyscale)](img/sb5/unused/g3_set10_D39915.png)
![Set 3/11: the unreached font sheet (greyscale)](img/sb5/unused/g3_set11_D3A7AC.png)

## Caravan version: what changes

- ★ **New: a different full-power kit.** The full-power routine (`$C4:2926`, used by 0719 and 2657) stores the items
  byte `$4ED5` as `$0E` and ORs in `$01` (remote control) only if `$1D1A` bit 0 is clear; retail stores `$07`. So the
  Caravan adds item bit `$08` (not identified) and can leave out the remote. Mesen: 0719's boss rush gives `$0F`
  (8 bombs, 8 fire); retail 3879 with the full-power flag gives `$07`. The routine also clears the HYPER save
  slots, and the object allocator (`$C5:463F`) returns `$FF` when no slot is free (retail leaves junk).

- Header title `SUPER BOMBERMAN 5G`. Code/script banks `$C0-$C7` and data bank `$D1` differ. `$D1` has
  `$1DB` bytes added at `$D1:A000` (a pointer table) and `$1C` at `$D1:EFCF`; the rest is shifted
  addresses.
- WRAM from `$6249` up moves `$1E` bytes higher (`$6253`→`$6271`, `$6273`→`$6291`, `$625F`→`$627D`),
  and the editor block moves `$1F` (`$62DE`→`$62FD`). The 4-digit buffer `$6241` and `$6245-$6248`
  don't move.
- Battle stages 11-13 unlocked at boot (above).
- Two extra option codes, 0719 and 4737 (above). All 10 retail codes behave the same (Mesen, RAM
  flags).
- Same character-password codec, at addresses shifted by `$18` (`$C5:6579` reads the buffer), with the
  same XOR and checksum: the routine differs only in address operands.
- Same title logo, same default timers seen in Mesen (battle 2:00, Normal stages 3:00).
- No new ASCII text.
- ★ **A fourth Misobon setting, ハイパー (HYPER).** On the battle rules screen, Right from スーパー on the みそボン row
  gives ハイパー (rules byte `$7E627B` bit `$40`; menu script `$C6:9187`, label graphic `$83`); retail stops at スーパー.
  With it, a player who returns from the Misobon cart takes the stats of the player they blew up: `$C4:37F9` saves
  each player's bombs (`$4EBD`), fire (`$17CA`), speed (`$15EA`), `$15D2` and `$4ED5` at death, `$C4:37EB` records
  the Misobon kill, and `$C4:3822` (HYPER only, from `$C4:2B75`) copies them to the returning player. Seen in Mesen:
  the victim had 5 bombs, fire 6, speed 3, and the killer came back with exactly those (スーパー: 1 / 2 / 1).
  ![Caravan HYPER and retail](img/sb5/hyper_misobon_caravan.png)
- Screen by screen (round 2): the same input script ran on both ROMs (Hudson logo, intro, title,
  options, option password, battle menu, single/tag, player select, character select, rules, stage
  select, battle start, Config Battle menu, Normal menu, file select, zone map, stage 1-1) and the
  screenshots were compared pixel by pixel. All are identical except the title logo (483 pixels in
  the SUPER lettering: the colour-cycle phase, not the art), the zone map (a blinking marker caught
  in another frame) and the stage select, where Caravan offers stages 11-13 (12 presses right from
  stage 1 land on stage 13 in Caravan and wrap to stage 3 in retail). The demo stages differ only by
  the random soft-block layout.

![Stage select after 12 presses right: retail (stage 3) and Caravan (stage 13)](img/sb5/caravan_stage_select.png)

## Unused and debug content

- ★ **New: a cut computer-only battle.** `$1D1C` is only ever cleared (`$C0:31BF`); nothing writes it, not even the
  attract demos. Set, it makes every fighter a computer (`$C4:2A08`), sets `$1D26` = 1 (`$C4:0074`), the time byte to
  2 (`$C5:0E11`, a 3:00 clock) and skips the pause check (`$C5:0046`). Held at 1 in Mesen into battle room `$74`:
  all five fight on their own, then the round stops at 0:28 after the time-up fill with no results screen.
  ![Normal battle, the computer-only battle, later in the round](img/sb5/unused_com_battle.png)
- ★ **New: an unused object shift.** `$1CBD`/`$1CBE` are zeroed every frame (`$C0:4733`) and subtracted from the
  X/Y of every object of type `$11` or higher (`$C0:4743`); nothing sets them, so it looks like a camera-scroll
  correction no task uses. Forced in Mesen, sprites drift while it is held.
- ★ **New: a cut OPTION page on the title menu.** The title script (`$C7:185B`) handles a third page, `$1036`=2,
  that nothing sets: row 0 opens the PASSWORD screen (scene 7, `$C7:196D`) and rows 1 and 2 set `$6290` to 0 or 1
  with sounds `$1002`/`$1003`, like the second row of the OPTION screen (scene `$0B`). It has no graphics of its
  own: with PAR `7E1036:02` the title keeps its NORMAL GAME / BATTLE GAME / OPTION labels, Start on the top row opened
  PASSWORD and the other two rows set `$6290` to 0 and 1 with no change on screen. While it is held the 1P/2P page and
  the Battle menu can't be opened.
- ★ **New: the title menu reads controller 2.** `$C7:187C` takes A or Start from pad 2 alone; a 1P Normal game
  started there sets `$1D25`=`$1D24`=2, so player 2 plays. Played in Mesen with pad 2 alone: 1-1 starts with only the
  black bomber, in the top-right corner. The same on English and Caravan (`$C7:18C9`), played.
  ![1P game started from controller 2](img/sb5/title_controller2.png)
- ★ **New: script leftovers.** Scene `$06` (`$C6:E699`) has only a window-wipe handler (event `$13`) that nothing
  raises and no start handler. Five script blocks are never reached: an older 6-letter name entry at `$C6:D269`
  (Up/Down cycle 82 symbols into `$7E:62E0`), four panel slides at `$C6:BA94`-`$C6:BBA2`, scene `$06`'s wipe, and two
  good-ending leftovers (`$C6:EAFF` repeats `$C6:EC8C`; a fade at `$C6:F2BC`). The battle-stage switch has a 14th
  case (`$C6:830A`) that replays stage 2's room (`$78`); PAR `7E625A:0E` on the stage select reaches it. Raising the
  stage count with `7E6245:0E` instead locks the select on stage 14: the preview tables at `$C6:7ED2` stop at 13, the
  screen fills with garbage and the script hangs at `$C6:A4A4`. The rest of banks `$C6`/`$C7` outside the
  scripts is tables and 48 KiB of tile graphics (`$C7:4000`-`$C7:FFFF`).
- ★ **New: a second text-window mode.** Bit 0 of `$0341`, set only by the uncalled entry `$C0:0012`, makes the
  window drawer (`$C0:0115`) draw each window again `$20` columns earlier; forced in 1-1, the HUD bar appears twice.

- **Cut passwords**: the orphaned handlers above, including invincibility (★ New). The code that does
  set `$6253` is the ending/demo natives at `$C5:6DEC`-`$C5:6E93` (players can't die in those scenes).
- **Dormant boss-rush full power** in retail (`$6254`, ★ New).
- The debug menu text and debug rooms: see the next section.
- Unused graphics: see "Unused graphics sets" below.
- Script natives 67/68 (Gold flag) and the SRAM signature strings `CONFIG BATTLE DATA Ver 1.00` /
  `SuperBomberman5 by Hudson ver0.9` (Known) are read at boot (`$C0:47F6`, `$C0:4A94`).

## Round 3: hidden-content sweep

Method for this round: 13 new Mesen runs (every room `$0D`-`$AE` loaded through `$6248`, 360 frames of
looking plus 1,200-1,600 frames of random play with `$6253` held so the player survives; both endings for
9,000 frames; Bowling Bomber, the certificate and the menu scenes), merged with every earlier retail log and
the English ROM's log (code bytes copied over only where the two ROMs are byte-identical): 97,779 code bytes,
up from 71,301. `disasm/sb5/` was regenerated from it (1,180 seeded entries, 63,038 instructions). The
earlier logs include the orphaned handlers and the END-picture script at `$C6:F126`, which round 2 forced to run, so those count
as "ran".

### Dead code

`tools/sb5/deadcode.py disasm/sb5 rom cdl` takes as entry points every JSR/JSL/JMP/JML target, the 251
script-op handlers (`$C2:04FA`), the native table (`$C2:0650`), and every label right after an exit that no
call or branch reaches (pointer-table or orphaned code). **2,604 entry points, 720 never ran**: 71 natives,
55 script-op handlers, 391 labels after an exit and 203 routines whose callers never ran either. Most of the
391 are data that the disassembler's guesser decoded as code (the sprite tables at `$C5:8000` are the largest),
so 720 is an upper bound. The ones read and worth reporting:

| Address | What it is | Class | Status |
|---|---|---|---|
| `$C0:0AFC` | `LDA $2C / CMP #$33 / BNE / JML $80:F345`: holding L+R+Select+Start jumps to the native-mode reset entry (`$F345` = `SEI SEC XCE`, falling into the RESET code at `$F348`). Nothing calls it and no pointer to it exists (no `FC 0A` operand anywhere). Same bytes at the same address in Caravan and English | truly unreferenced: a **cut soft-reset combo** | ★ New |
| `$C5:6806` | looks up `$1D1F` (the scene the orphaned handler `$C5:6934` stores) in a byte-pair table at `$C5:6825` to set `$1D22`. The table's first byte is `$00`: it is empty and the lookup always fails | cut feature, the other half of the cut-password handler | ★ New |
| `$C5:6934`-`$C5:69D8` | the eight orphaned password handlers | truly unreferenced | Known (round 1) |
| `$C3:4C13` | the enemy step while the clock item runs: item 8 (`$C5:42D3`, pickup table `$C5:4195`) moves every enemy to `$C5:4319` for `$03C0` frames (`$F0` in room `$6F`); `$C3:4C13` sets `$1FF3` = `$FF` so the blast check `$C3:4B7B` still runs but the movement callback is skipped, blinks the palette near the end, and `$C3:4C6E` / `$C5:4326` restore the enemy | reachable: item 8 is in the soft-block lists of rooms `$26 $38 $44 $49 $4A $55 $63 $64`; the coverage never picked one up | identified (Mesen, forced pickup: `$1FF3` written on 986 frames of the ~994-frame freeze) |
| `$C5:6E37` (native `$D0`), `$C5:6D1E`, `$C5:6D9F`, `$C5:6DC1` | the demo/ending natives that set `$6253` and the player blocks | reachable: scene points not played to | — |
| natives `$29`-`$3E` (`$C1:4747`-`$C1:4B82`), `$8D`-`$90` callers | cutscene and text natives | reachable only in the story scenes between zones, which the room sweep skips | — |
| the 55 script-op handlers | ops that no script we ran used (mostly 16-bit compare/branch variants) | not covered | — |

No code that applies the debug menu's REST/TIME/POWERMAX lines turned up anywhere.

### Input codes

`tools/sb5/padscan.py <asm dir>` splits banks `$C0`-`$C7` into routines and reports each routine that reads
`$4016/$4017`, `$4218-$421F` or the game's pad copies (`$19-$1E` raw, `$2C-$30` held buttons A X L R B Y Sel St,
`$31-$35` held d-pad, `$36-$3A` new presses, `$3B-$3F` new d-pad, `$40-$44` auto-repeat), marking compares with
a multi-button constant, compares against a table, and counters. On all three listings: **34 pad-reading
routines in retail and English, 37 in Caravan** (the three extra are listing coverage; the same code is in
retail), 11-12 flagged. Each flagged one was read:

| Routine | What it is | Verdict |
|---|---|---|
| `$C0:0AFC` | L+R+Select+Start → reset (above) | dead, cut combo, ★ New |
| `$C1:75F9`/`$C1:7677` | the title-screen X-tap counter (stages 11-13) | Known; window measured in round 2 |
| `$C0:0A56` | builds the pad copies and repeat timers | plumbing |
| `$C0:F1D7`, `$C0:F29F` | multitap (MULTI5) reading and connect check | plumbing |
| `$C4:47B1` | escape counter: 20 d-pad presses (`$4EED`) free a trapped player | gameplay |
| `$C5:05B5` | Normal mode: the partner presses Start (`$2C` bit 0) to spend a shared life (`$1D23`) | gameplay |
| `$C4:0174`, `$C4:30DD`, `$C0:3A61` | COM AI and cursor code that write the pad copies | not codes |
| `$C5:3440`, `$C5:8633` | data decoded as code | none |

The menu scripts read the pads themselves: script ops `30`-`35` (handlers `$C2:18D8`-`$C2:1916`, table `$C2:1917`)
pick a pad (`$1042`, 0-4, 5 or more = all pads ORed) and AND new presses (`$36`), held buttons (`$2C`), new d-pad
(`$3B`), auto-repeat (`$40`) or held d-pad (`$31`) with a mask into the accumulator. The scripts make 195 such tests.
A combo is two tests in a row. Two of them are hidden codes:

| Script | Hold, then press A | Effect | Status |
|---|---|---|---|
| `$C6:A4A9` (from the battle stage select, `$C6:A2E0`) | **R+L** / **R** / **L** / **X** | turns a battle code back on without typing it: R+L 0926 (`$6246`=3), R 4622 (`$6246`=1), L 0413 (`$6246`=2), X 0110 (every soft block holds an item). Works only for codes already in the code history (`$6273`, saved to SRAM `$1E8`), and a layout code typed this session (`$6274` = 1, 2 or 4) wins | ★ New. All four played in Mesen with nothing typed: R room `$75`, L room `$76`, X every soft block with an item, R+L+X 0926's layout with 0110's items. The same on English and Caravan (`$C6:A4F6`, history `$6291`/`$6292`), played |
| `$C7:12C6` (Normal zone map, A on a stage) | **X+Y** / **Select+Y** | X+Y turns 2657 back on (`$6274`=8, `$6254`=1: 1-1 starts with 8 bombs and 8 fire); Select+Y turns 5656 back on. Same rule: the code must be in the history | ★ New. Both played in Mesen: X+Y 8 bombs and 8 fire in 1-1, Select+Y 9 lives (`$1D23`) and the 8:00 clock. The same on English and Caravan (`$C7:1313`; X+Y gives Caravan's own kit), played |

![Hold R+L+X, R, L or X and press A on the battle stage select, nothing typed](img/sb5/code_memory_battle_RLX.png)
![Hold X+Y or Select+Y and press A on the zone map: 2657's full power, 5656's lives and clock](img/sb5/code_memory_map_XY.png)

### Unset flags

`tools/sb5/flags.py <asm dir> rom cdl [--direct]` lists WRAM bytes that are tested (load, compare or BIT then a
branch) but never set: STZ and stores of 0 don't count; indexed stores count over `base..base+$7F` unless
`--direct`; script ops that take a WRAM address count as writes, including `7B` (INC). **220 tested
addresses; 38 with no executed setter under `--direct`.** Most are sound-driver and actor plumbing
(`$0393-$039C`, `$1782-$1784`, `$17FA/B`). A second run put write watches on all candidates through a 19-scene
sweep and logged every nonzero write with its PC. The ones that matter, each set in Mesen:

| Address | Tested at | Set by | Effect in Mesen | Status |
|---|---|---|---|---|
| `$6253` [`$6271`] | `$C4:2D2B` | orphan `$C5:6951`, demo natives | invincible (round 1); PAR re-tested below | Known (round 1) |
| **`$0E23`** | `$C4:2D31` (right after the `$6253` check), `$C5:0460` | **nothing**: only `STZ` at `$C5:0404` | **invincible and the stage clock stops**: `$C5:0460` skips the clock tick (`$0E1C-$0E1E`) while `$0E23`, `$0E20` or `$0E21` is nonzero. Same address in all three ROMs. It is Super Bomberman 3's boss-dead freeze, which that game sets when a boss dies | ★ New |
| `$0E20`/`$0E21` | `$C5:041A`, `$C3:4C36` | a countdown (`DEC $0E20`) | a clock-stop timer; `$0E21`=1 held the clock to one second in 300 frames | reachable |
| **`$6258`** | `$C5:3FAD`; saved per file (`$C0:491C`), loaded at `$C0:49DE` | the certificate script, `7B 58 62` (INC) at `$C6:E08F`, only when the clear rate is 100 and `$6258` is 0 | a per-file **100% flag**. When set (outside Battle) every Normal room hides **more and rarer items**: the placer (`$C5:3F85`) takes list (room − `$0D`) + 155 from the table at `$C4:E5C7`, the 100% lists for rooms `$0D`-`$73`. 97 of the 103 rooms differ (`$58`-`$5A`, `$6D`, `$6F`, `$70` have no items either way); land mines appear only here (16 rooms), and remotes, pierce bombs, gloves, punches, kicks, hearts, clocks and 1-ups about double. In 1-1 a pierce bomb joins fire, bomb and speed; played in Mesen on four seeds, the pierce bomb was there every time. The certificate's うらめん ("back side") comments below go with it | ★ New |
| `$0F64` | `$C5:1FC8`, `$C5:2278` | the natives at `$C0:450D` (fixed arrows) and `$C1:5468` (turning arrows), both =2; cleared each room (`$C5:1365`) | **the arrow panels**: while set, a bomb resting on an arrow tile (`$1BB2`) is sent off that way like a kick (`$C5:2257`). Used on battle stage 7 (rooms `$8C`-`$8F`) and Normal 4-10 to 4-13 (`$43`-`$46`). In room `$8C` bombs on the arrows were pushed; in 1-1 there are no arrow tiles, so holding it there did nothing | identified |
| `$1FF3` | `$C3:4BCA` | `$C3:4C13` (the clock item's freeze) | set and cleared within each frozen enemy's step; holding it alone does nothing visible | identified |
| `$1D1F` | `$C5:680F` | orphan `$C5:6934` | lookup table empty, so no effect is possible | dead (above) |
| `$6254` | `$C4:2908` | script (`$C2:1AF1`) in the Normal menu; 0719 on Caravan | boss-rush full power (round 1) | Known |

### Text

There are only two text tables: the drawer `$C0:0000` reads its base from `$80:8000+3×$0340`, and only tables 4
(`$D1:0000`) and 6 (`$D1:A000`) are valid. Retail has **254 messages in table 4 and 246 in table 6**. Caravan has
247 in table 6 (one extra, `$F6`, an 8×2 tile window, by its tiles a small logo or icon). English has 249
(`$F6`-`$F8`; `$F7` is a 32×30 + 32×12 screen map). All 500 retail messages decode with no error
(`tools/sb5/textdump.py rom list`). Two fixes to `textwin.py`: the decompressor's history is a zero-filled
256-byte ring (back references before the start read 0; the old list version raised errors on 241 messages),
and the header always has the x/y bytes (flag bits only make the drawer ignore them).

**The drawer argument is message+1** (`$C0:0024` DECs it). So `FF 8D F1 06` (at `$C6:72BB` and `$C6:F13F`, the two endings) draws index
`$F0`, the END picture, and the debug text (index `$F1`, argument `$F2`) is drawn by no script found.

Most "messages" are not strings but tilemaps: whole 32×32 screens, frames, icons, and Japanese text drawn as
tiles from per-screen fonts. An exec hook on `$C0:0020` logged every (scene, table, message) drawn in all runs:
**114 drawn (66 + 48), 386 never drawn**. `textdump.py rom sheet dump name table first last out.png` renders
messages through a VRAM/CGRAM snapshot taken in Mesen (21 scenes). The undrawn ones are mostly story-scene and
zone-map maps (the sweep never played the cutscenes) whose fonts are in no snapshot, so they render as junk and
could not be read. The readable block is the certificate (認定状):

- Table 4 `$64`-`$85`: the rank titles, each + ボンバー: あかちゃん (baby), ださださ (totally lame), へなへな (feeble),
  チキン (chicken), リーダー (leader), グッド (good), よわよわ (weakling), はやどき (rushed through?), ボスキラー (boss
  killer), おみごと (splendid), へろへろ (worn out), つわもの (veteran), あまちゅあ (amateur), まあまあ (so-so),
  そろそろ (getting there), いまいち (not quite), ちゃくじつ (steady), よくばり (greedy), いじん (great man),
  へんじん (oddball), たつじん (expert), がまん (patient), ぎりぎり (just made it), ビクトリー (victory),
  バッドエンド (bad end), まぬー (dimwit?), パーフェクト (perfect), こんじょう (guts), しゅうさい (prodigy), めいじん
  (master), てんさい (genius), せんにん (sage), かみさま (god). Only あかちゃん was drawn in our runs; the rest
  depend on the clear rate and route, so they are not unused. The certificate script (`$C6:E120`-`$C6:E449`) gives
  ださださ for a clear rate under 5% (but not 0), はやどき for under 25% with boss 9 or 10 beaten (an ending reached
  in a hurry), and まぬー for 100% when the last Normal room entered (`$1046`) is `$70`, the bad-ending boss; any
  other 100% gets パーフェクト.
- `$8A`-`$A8`: the comment lines, e.g. クリアするのに10ねんかかりそう ("looks like clearing it will take you 10
  years"), ボスとたたかってないぜ！にげたな ("you haven't fought the bosses, you ran away!"),
  ラストがバッドエンドなんてわらっちゃうね ("ending on the bad ending, that's a laugh"),
  ついにうらめんまできたね こんじょういれてがんばれ ("you finally reached the back side, put your guts into it")
  and ついにうらめんも100% きみかみさまになれるぞ ("back side at 100% too, you can become a god"). The うらめん lines
  go with the `$6258` 100% flag, which counts the first 100% clear (see the 100% password screen).

![Certificate rank titles and comments, table 4, through the certificate's VRAM](img/sb5/text_certificate_ranks.png)

★ **Menus in plain text, from before the graphic ones.** One 8×8 font in the game (graphics group 3, set 11,
`$D3:A7AC`, 192 tiles: `$01`-`$3A` ア..ン with the small kana and marks, `$40`-`$5F` two-tile digits, `$60`-`$BF`
labels and window frame) is loaded by no scene. With it, about 30 windows of table 4 read as the game's menus
written in kana: the file menu (`$08`, `$0A`, `$0B`), game over (`$52`, `$53`), the battle menus (`$4A`, `$4D`),
Config Bomber's create, body, ability, save and load screens (`$4B`, `$4E`, `$5C`-`$62`), the rules (`$55`), Maniac
settings (`$56`-`$58`), teams and stage (`$59`, `$5A`), BATTLE START (`$5B`), the character pick (`$54`, `$61`) and
the bowling prize table (`$B3`). The finished game does all of these as graphics screens. The clearest is `$B4`:
**コウジチュウ (under construction) / ココニハ ボーリングボンバー ガハイリマス** ("the Bowling Bomber goes
here"). None has a producer: every store of a message number was enumerated (constants, the seven tables, and the
script's stack calls through op `4A`, which the first pass missed), and a BizHawk run through the menus logged
every drawn message without one of them appearing. The shots are the game's own drawer and font, forced on the
Battle Mode scene, so the green is that scene's palette and the hand its cursor; two cells fall on tiles that
scene leaves blank.
![Six of the unused menu windows (BizHawk, the game's own drawer)](img/sb5/unused_menus.png)

Also never drawn, and now shown through the game's own drawer in BizHawk (a 56-byte stub at `$C0:DAC6`, called
from `$C0:0022`, adds a byte of work RAM to the message number, so the game draws an unused message where it draws a
used neighbour, on the real screen with that screen's graphics):

- ★ **Five zone-map labels** of table 4. The used boss-node labels `$38`, `$3B`, `$3D`-`$3F`, `$41`-`$45` read A to J;
  the unused `$39`, `$3A`, `$3C`, `$40`, `$46` read **A2, A3, B2, E2, J2**. Their node ids (`$20`, `$21`, `$23`, `$27`,
  `$2D`) are in none of the six node tables (`$C2:1070`).
  ![The five unused labels in the zone 1 map header, with used ones beside them](img/sb5/unused_zone_labels.png)
- `$E0` of table 4 is **START** in the ZONE banner's lettering (drawn in place of the banner `$DF`).
- ★ Table 6: **BATTLE counts 6, 7, 8, 9** (`$06`-`$09`; the rules screen's count stops at 5), **eight more item
  icons** in the Config Bomber ability screen's style (`$B0` a vest, `$B1` a clock, `$B2` a Bomberman face, `$B3` a
  marked brown block, `$B7` a flame with a face, `$BB` and `$BC` skulls, `$BD` a heart with a face; the ability table
  `$C6:7F37` has only the nine Config items), a dash for the file screen's clear rate (`$C8`, beside the `%` of
  `$C7`), and the editor's whole hiragana set as two sheets (`$A2` blue, `$AC` red).
  ![Table 6's unused cells, each in place of a used neighbour](img/sb5/unused_table6_cells.png)
- `$EF` of table 6 is a second copy of the good ending's Bomberman silhouette (`$EC`): the same 208 tiles without the
  priority bit.
  ![The silhouette, its unused copy, and the END picture of both endings](img/sb5/ending_silhouette_END.png)
- `$D1`, `$D3`, `$D4` of table 6 are the digits 5, 7, 8 of the 0-9 set (`$CC`-`$D5`) of the 100% password screen;
  0926, 4622 and 0413 have no 5, 7 or 8.
- Not drawn: a 32×26 window (`$74`; its graphics aren't on the rules, data-load or Config Bomber screens) and the debug
  menu's text (`$F1`-`$F5`, whose font is never loaded). Drawn by the game in place of the Battle menus, `$74`
  shows the right frame with the wrong glyphs; the older battle-setup font (set 3/11) doesn't fit it either. English's three extra messages (`$F6`-`$F8` of table 6) have no producer either.

A second trace covered the screens the first one missed: game over (CONTINUE and END), the maps of zones 1-5, the
file screens, the option password screen, every Config Bomber screen including DATA SAVE, Bowling Bomber, the
certificate, both endings, the score board and DRAW GAME. It drew 76 messages of table 4 and 91 of table 6, and none
of them is on the never-drawn lists: the plain-text file, game over, load/save and bowling menus don't appear on
the finished game's screens for those things. (Bowling Bomber and game over were reached by forcing the scene and
the stage clock.)

English vs Japanese: 75 messages of table 4 differ, 72 of them in window layout (`$64`-`$A8` = the certificate,
and `$03`-`$06`, `$DC`); 47 of table 6 differ, 10 in layout. Caravan's tables are byte-identical to retail
apart from the extra `$F6`.

### Maps

**Format** (found by write-watching the live map `$7E:1052` during a room load; `tools/sb5/maps.py`):

- Script op `0A <layout> <set>` (`$C2:0BED`) stores `$1B7E`=layout and `$1B7D`=set; op `0C <layout>` (`$C2:0C0C`)
  loads another layout into the same room (the second BG layer); `$C0:3550` builds it.
- Layout *n*: `$D0:A000+3(n−1)` points to a 3-byte entry that points to a stream for the text/tile decompressor
  (`$C0:1CB0`): 256 bytes, a 16×16 grid of cell types (field = columns 0-14, rows 0-12), unpacked to `$7E:2500` and
  copied to `$2400`. The first pointer is `$D0:A297`, so the table has **221 layouts**.
- Set *s*: `$D0:8000+2(s−1)` → a cell type → attribute table (bank `$D0`). Attributes go to `$2700`/`$2800` and,
  masked with `$B0`, to the collision map `$7E:1052` (16 bytes per row): bit 7 solid, `$30` soft block. Type 0 is
  always solid. `$D0:0000+2(s−1)` is the set's metatile table (4 BG tile words per type).
- Soft blocks are not in the layout: they are placed at room start (randomly in Battle); the per-room item lists
  are the table at `$C4:E5C7` (read with DBR `$84`).

**Room ids:** `$0D`-`$66` stages, `$67`-`$70` bosses, `$71`-`$73` bonus rooms, and **`$74`-`$A7` = the 13 battle
stages × 4 layout codes** (normal, 4622, 0413, 0926): stage *k*, code *v* is room `$74+4(k−1)+v`, so `$9C`-`$A7`
are stages 11-13. Then `$A8` Bowling, `$A9`-`$AB` endings, `$AC`-`$AE` debug rooms.

**Coverage:** a run logged every write to `$1B7D/$1B7E` while each room `$0D`-`$AE` loaded: 158 rooms use **220 of
the 221 layouts**. The one left, `$9A`, points to the same stream as `$9B` (battle stage 1): a duplicate pointer,
not a cut map. Every Normal room `$0D`-`$73` is reachable from 1-1 in the exit graph (`scripts.py routes`); only
the debug rooms `$AC`-`$AE` (Known) are outside it. **No cut rooms.**

Renders in `docs/img/sb5/maps/`: `rooms_zone1.png` … `rooms_zone5b.png`, `rooms_bosses_bonus.png`,
`rooms_battle.png` and `rooms_other.png` are Mesen screenshots of every room, labelled with room id, name, layout
ids and stream addresses; `room_layouts.png` is the decoded collision grid of every layout each room loads (grey
solid, green floor, blue other attributes). Second layouts (op `0C`) are BG-layer maps and show mostly solid.

![Zone 1 rooms](img/sb5/maps/rooms_zone1.png)

### Cheat codes

All verified with Mesen's own cheat engine (`emu.addCheat`, PAR type; Mesen takes the 8-digit form without the
colon) on unpatched ROMs, and added to `sb5_codes.json` with `section: "cheat"`:

| Code | Effect | Verified on | Status | Game Genie (same test) |
|---|---|---|---|---|
| `7E6253:01` (Caravan `7E6271:01`) | invincible: own bomb in 1-1, the player survives (without it one blast kills him once the stage-start blink has run out, `$15A2`=`$81`; there is no heart or shield at the start, `$1662`=0) | retail, English, Caravan | Known address (round 1), PAR form new | `6D44-5727` (Caravan `6D45-5DF7`): `$C4:2D2F` (Caravan `$C4:2D70`) `BNE` -> `BRA`; survives, all three |
| `7E0E23:01` | invincible **and** the stage clock stops | retail, English, Caravan | ★ New | `6D44-5727` `6DD1-7499` (Caravan `6D45-5DF7` `6DD1-7499`): also `$C5:0469` `BNE` -> `BRA`; survives, clock frozen, all three |
| `7E6248:xx` + any option password | room/scene select: `AC`, `AD` and `2B` (3-1) each started after 4622 | retail, English | New (the known `7E1038` is a work byte) | none (no single ROM read of `$6248` found) |
| `7E6248:AC` / `AD` / `AE` | the three debug rooms | retail, English | Known rooms, new code | none |
| `7E6258:01` (Caravan `7E6276:01`) | the 100% item lists in every Normal room: more power-ups, and land mines | retail, English, Caravan | ★ New | `DD78-EDB5` (Caravan `DD7A-E4F5`): `$C5:3FB2` (Caravan `$C5:3FC8`) `BEQ` operand -> `00`, so the 100% lists are always used; pierce bomb in 1-1 with the flag at 0, all three |
| `7E6248:0C` + any option password | the debug stage select (scene `$0C`, above) | retail, English, Caravan | ★ New | none |
| `3061E9:01` | Gold Bomberman on the Battle character select (the read of SRAM `$1E9` is patched; SRAM stays 0) | retail | ★ New | `CB0B-7DA4` `DF0B-7FD4` `3C0B-7F04` `3C0B-7F64` (Caravan `CB0B-7404` `DF0B-7464` `3C0B-74A4` `3C0B-77D4`): `LDA $3061E9` -> `LDA #$01` + 2 NOPs; Gold shown, all three |
| `7E6245:0D` | battle stages 11-13 without a turbo pad (`$6245`=13 at the Battle menu) | retail, English | New (the known `7E625A` sets the chosen stage instead) | `D20A-7FD4` (`$C0:48C3` `LDA #$0A` -> `#$0D`): `$6245`=13, retail and English |
| `C56983:01` (ROM) | 3879 boss rush starts fully powered (8 bombs, 8 fire, speed `$0200`, items `$07`): Caravan's 0719 on retail | retail, English | ★ New | `DF16-5D21` (the same byte): 8/8/2/7, retail and English |

![7E6258:01: the block next to the start of 1-1 holds a pierce bomb instead of a speed up](img/sb5/cheat_7e6258.png)
![PAR test, own bomb at the start of 1-1: no code, 7E6253:01, 7E0E23:01 (top: blast, bottom: 200 frames later)](img/sb5/par_invincibility_none_6253_0E23.png)
![3061E9:01: Gold Bomberman bottom right](img/sb5/par_gold_3061E9.png)

### Not verified (round 3)

- The soft-reset combo `$C0:0AFC` never runs (nothing reaches it); read only.
- Table 6 `$74`: no screen with its graphics found. The debug menu text `$F1`-`$F5`: its font (set 6/3) is never
  loaded. The three table-driven stores of the graphics group (`STA $0AE7`) can't load it either: `$C1:09C0` runs
  the palette animations (table `$80:88AB`, palettes only), `$C2:26E8` is the object spawner (184 entries at
  `$80:CDE0`, groups 0, 3, 4 and 8), and `$C2:2008` is object-script op `$12`, a sprite-set load no script uses (★ an
  unused op). The sprite path takes only format 5 (`$C0:190C`) and set 6/3 is format 3: pointing a spawn entry at
  it in Mesen only made that object fail to appear.
- The message trace didn't reach the story scenes between zones or the character password screen after a valid
  code; table 4 `$F3`-`$FC` weren't examined.
- `3061E9:01` on Caravan and English (same code bytes, not run).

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

- ★ **Super Bomberman 3's 5656, orphaned.** `$C5:68B7` is SB3's 5656 handler (`$C2:6A62`): `LDA #$7F`, store to
  `$35D1`, then the Battle-menu tail. Nothing reaches it; 5656 points elsewhere. `$35D1` is SB3's player-colour
  index `$4C0C`: still set to `$FF` at boot (`$C0:31B9`) and never read, and the code that would give that player
  colour 5 (yellow) survives unreached at `$C4:2A52`. Same in Caravan (`$C5:68DB`) and English.
- ★ `$0E23` is Super Bomberman 3's boss-dead freeze (`$7E:17EA`): the same two readers (clock `$C5:0460` / SB3
  `$C2:589A`, hit `$C4:2D31` / SB3 `$C4:0691`). SB3 sets it when a boss dies; here only `STZ` remains.
- ★ The orphan handlers `$C5:698D` and `$C5:6934` are near copies of SB3's cut handler `$C2:6AD5` and stage-start
  tail `$C2:6AAD`. The soft reset `$C0:0AFC`, window mode `$C0:0012` and raster split `$C0:F8E6` are SB3's, equally
  unreachable there. The computer-only battle flag `$1D1C` sits where SB3 has its live `$0343`.

## ★ Unused text, translated

The kana windows of table 4 ("Menus in plain text" above), decoded with `tools/sb5/textwin.py` and read through the
font of graphics group 3, set 11. The text is katakana only; dakuten are separate tiles, folded in here. Nothing gives
any of these message numbers, and nothing loads the font. The English build keeps them unchanged, typos included.
Several are almost word for word the Super Bomberman 4 battle menus. `$B4` and the `$F1` debug menu are translated
above.

| Address | Text | Translation | Why it's unused |
|---|---|---|---|
| ★ New `$5F`, file `0x1149D1` | ノウリョクセッタイ / ナマエノセッテイ / キホンノウリョク / ツイカノウリョク / セーブ / アト 12 P / デグチ | Ability settings / Name setting / Basic abilities / Added abilities / Save / 12 P left (a sample value) / Exit | no producer; font never loaded |
| ★ New `$4C`, file `0x112F91` | タイセンニンズウヲ エラベ / 1..5 | Choose the number of combatants! / 1..5 (a blunt order; the other windows ask with エランデネ, "pick, won't you") | no producer; font never loaded |
| ★ New `$B3`, file `0x116993` | ドンナアイテム トレルカナ / ストライク / rows of 9, 7, 5, 3 and 1 `:` tiles, each followed by マデ | What item can you get, I wonder? / Strike / up to 9 / up to 7 / ... / up to 1 (a Bowling Bomber prize table) | no producer; font never loaded |
| ★ New `$56`, file `0x113A37` | マニアックステージノセッテイヲシテネ / アイテムセレクト / ハンデキャプ / バトルスタート | Set up the Maniac stage / Item select / Handicap / Battle start | no producer; font never loaded |
| ★ New `$08`, `$0A`, `$0B`, file `0x110B43`, `0x110DDE`, `0x110F40` | ノーマル モード / サイショカラ / ツヅキカラ / ファイルヲケス; ドノファイルノツヅキデスカ / ファイル 1 / ファイル 2 / ファイル 3; ドノファイルヲケシマスカ / ファイル 1..3 | Normal mode / From the start / Continue / Erase file; Which file are you continuing? / File 1 / File 2 / File 3; Which file do you want to erase? / File 1..3 | no producer; font never loaded |
| ★ New `$09`, file `0x110C88` | ゾーン 1 ノ セカイ | The world of Zone 1 (a zone title card) | no producer; font never loaded |
| ★ New `$4A`, `$4D`, file `0x112CDA`, `0x113138` | タイセンモードヲエランデネ / コンフィグバトル モード / マニアック モード / バトルロイヤル モード; タイセンモードヲエランデネ / シングルマッチ / タッグマッチ | Pick a versus mode, OK? / Config Battle mode / Maniac mode / Battle Royale mode; Pick a versus mode, OK? / Single match / Tag match | no producer; font never loaded |
| ★ New `$54`, `$61`, file `0x1136E1`, `0x114C60` | ドノキャラヲツカウカ キメテネ / 1: .. 5: / ∞; キャラクターヲエランデネ | Decide which character you will use; Pick a character, OK? | no producer; font never loaded |
| ★ New `$55`, file `0x1138A1` | ルールセッテイヲキメテネ / コンピュータ レベル / バトル / タイム / サドンデス / ミソボン / ボーリングボンバー | Decide the rule settings / Computer level / Battle (count) / Time / Sudden death / Misobon / Bowling Bomber | no producer; font never loaded |
| ★ New `$57`, `$58`, file `0x113BD5`, `0x113D99` | カクキャラノヒットPヲキメテネ / 1..5 プレイヤー / デグチ; アイテムノセッテイヲシテネ / a grid of ∞ marks / アト __ コ | Decide each character's hit points / Player 1..5 / Exit; Set up the items / (each count ∞) / __ left | no producer; font never loaded |
| ★ New `$59`, `$5A`, `$5B`, file `0x113FBC`, `0x1141B6`, `0x114320` | チームメンバーヲキメテネ / 1..5 / タイケツ / 1..5; ステージヲエランデネ; バトル スタート | Decide the team members / ... / Showdown; Pick a stage, OK?; Battle start | no producer; font never loaded |
| ★ New `$4B`, `$4E`, file `0x112E0F`, `0x113241` | コンフィグサクセイモード / データノカンリ / ノーリョク / ボディ / イグジット; コンフィグサクセイモード / 1..5 プレーヤー | Config creation mode / Data management / Abilities / Body / Exit; Config creation mode / Player 1..5 | no producer; font never loaded |
| ★ New `$5E`, file `0x114825` | コンフィグボンバー / ボディノセッテイ / ヒダリ  マエ  ウシロ / ドノボンバー / ドノカラー | Config Bomber / Body settings / Left, Front, Back (view angles) / Which bomber? / Which colour? | no producer; font never loaded |
| ★ New `$5C`, file `0x11448D` | ドノデータヲロードシマスカ / シンキサクセイ / パスワード / タイセンランキング / ナマエ  ウイン  ロスト  アヴェ | Which data do you want to load? / Create new / Password / Battle ranking / Name, Win, Lost, Ave(rage) | no producer; font never loaded |
| ★ New `$5D`, `$60`, `$62`, file `0x1145CF`, `0x114BA1`, `0x114D9C` | データ 1..10 / デグチ; ドコニセーブシマスカ / パスワード; データ 1..10 | Data 1..10 / Exit; Where do you want to save? / Password; Data 1..10 (save slots) | no producer; font never loaded |
| ★ New `$52`, `$53`, file `0x11342A`, `0x11358F` | ゲーム オーバー / コンティニュー / エンド; ゲーム オーバー | Game over / Continue / End; Game over | no producer; font never loaded |

Typos in the ROM: `$5F`'s heading ノウリョクセッタイ is a slip for セッテイ (設定, setting); as written セッタイ reads
as 接待, "entertaining guests", so "ability hospitality". The line under it spells セッテイ right. `$56` has
ハンデキャプ for ハンデキャップ, with the small ッ missing.

## Files

- `tools/sb5/password.py`, `tools/sb5/password.mjs` (+ `test.mjs`): both codecs and the option tables.
- `tools/sb5/textwin.py`: text-window decompressor and decoder (`textwin.py rom 6 F1`; `textwin.py rom test`).
- `tools/sb5/textdump.py`: every message of both tables (`list`) and renders through a Mesen VRAM snapshot (`render`, `sheet`).
- `tools/sb5/deadcode.py`, `tools/sb5/padscan.py`, `tools/sb5/flags.py`: never-run routines, pad-reading routines, tested-but-unset flags (round 3).
- `tools/sb5/maps.py`: layout decoder and the map renders in `docs/img/sb5/maps/`.
- `tools/sb5/scripts.py`: script VM listing (`dis`) and the `0F` targets of every room script (`routes`).
- `tools/sb5/make_ips.py` → `patches/sb5_debug_rooms.ips` (debug-room passwords 0172/0173/0174, retail).
- `tools/sb5/gfxsets.py`: graphics-set table walker, CDL check and renderer (`docs/img/sb5/unused/`).
- `tools/sb5/lib.lua` (helpers, boot paths, savestates at the NMI), `typecode.lua`, `fuzz.sh` +
  `fuzzcases.py`, `run.sh`, `xref.py` (finds `$7E:xxxx` long accesses),
  `logo.lua` + `bgrender.py` + `croplogo.py` (logo rip).
- `disasm/sb5/` (retail, `entries.txt` from Mesen's CDL plus the handlers) and `disasm/sb5/caravan/`.
- Logo: `img/logos/sb5_jp.png`, rendered from BG1 of the title screen (VRAM tiles and map at
  `$3000`/chr `$0000`, CGRAM palette, index 0 transparent), cropped to 233×107. The Caravan logo
  renders identical pixel for pixel, so there is no separate file.
