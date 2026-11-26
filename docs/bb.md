# Atomic Punk / Bomber Boy (Game Boy, 1990-91): passwords

Bomber Boy (Japan, 1990) and Atomic Punk (USA, 1991) are one game. Read from the ROMs and checked in Mesen 2 (helpers in
`tools/bb/lib.lua`, `CODE=... tools/emu/run.sh bb tools/bb/test_codes.lua us|jp|eu`). Addresses are the same in both carts
unless two are given (US / JP).

Prior art: the GameFAQs "Atomic Punk" page (in `res/`). Marks: ★ **New**, **Known**.

| Dump | Header title | MD5 | vs Atomic Punk |
|---|---|---|---|
| Atomic Punk (USA) | `ATOMIC PUNK` | `76010c6ff6bd0c4e8ac934dc69fb96ab` | |
| Bomber Boy (Japan) | `BOMBER BOY` | `fc2d9eb9479543614b6e3d0d63c359aa` | its own grid and Game B letters |
| Bomberman Collection (Japan) (SGB Enhanced) | `BOMCOL` | `9fb9c42cf52dcfdcfbad5e61ae1b5777` | the Japanese cart, byte-identical, in banks 16-23 (again 24-31) of a 1 MB multicart with a 1996 menu; Game A and Game B codes typed there in Mesen give the same results |
| Dynablaster (Europe) | `DYNABLASTER` | `2eb9a6891fc79cd878d8bc12d04a0790` | the name, the title graphics and 21 bytes added in bank 2; the same codes ([below](#dynablaster-europe)) |

128 KB each. The title menu offers GAME A / BOMBER BOY (the adventure), GAME B / BOMBER MAN and VS. MODE; Game A and
Game B each have their own password screen.

![Atomic Punk title](img/bb/title_us.png) ![Bomber Boy title](img/bb/title_jp.png)

## Game A (Bomber Boy): 8 characters

CONTINUE opens INPUT PASSWORD: a grid of 32 places, 8 characters, END to check. `tools/bb/password.mjs` decodes and
encodes; `node tools/bb/test_password.mjs` round-trips every state.

| Cart | Grid (rows of 8) |
|---|---|
| Bomber Boy | `12345678` `ABCDEFGH` `JKLMNOPQ` `RSTUWXYZ` (no I, V, 9 or 0) |
| Atomic Punk | `12345678` `BCDFGHJK` `LMNPQRST` `VWXZ?!.=` (no vowels) |

The code stores each character's place, so the same state has a different code on each cart.

- The buffer `$C480-$C487` holds each character's place (0-31). `$01:44B2` / `$01:4497` turns it sideways: byte k
  (`$C490 + k`) gets bit k of every character, the first character in bit 7. Bytes 5-7 must be 0, which they always are.
- **Checks**: b1 + b2 + b3 = b0 and b1 ^ b2 ^ b3 ^ `$CA` = b4. ERROR !! otherwise.
- **Contents**: b1 → `$C0E9`, the islands cleared (one bit each); b2/b3 → `$C0E0`/`$C0E1`, the gold. That is all a
  code holds, so every state has exactly one code, and 1 string in 65,536 is valid.
- The game's own encoder (`$01:4670` / `$01:4655`, for the CONTINUE screen, from the copy kept at `$C9A0`) makes the
  same characters: with islands `$5A` and 9,999 gold it showed `K3RMPEGE` (Bomber Boy) and `M3VPSGJG` (Atomic Punk),
  as `password.mjs` does.

| Bit | Island | | Bit | Island |
|---|---|---|---|---|
| 0 | Cuolece | | 4 | Jagoraz |
| 1 | Windria | | 5 | Grad |
| 2 | Thulia | | 6 | Faria |
| 3 | Hevol | | 7 | Wather |

Names from `$00:0F79`; My Town, the hub you start on, has no bit. A new game is islands 0, gold 100 (`$00:08E2`).

- **Gold is 16 bits but capped at 9,999** (`$00:34E6`, `$00:379D`: past `$270F` it is set back to 9,999). The password
  takes any value up to 65,535 (`!!HH!H!G` loads 65,535); the cap applies the next time gold changes.
- **Faria is the last island**: it opens once the other seven are cleared (`$00:0EB7`, mask `$BF`).
- **All eight cleared goes to the ending** (`$00:0CA5`: `$FF` jumps to bank 3). `33FPS=J=` / `33DMPZGZ` play the
  closing scene and BOMBER BOY STAFF instead of opening the map; `$BF` opens the map. ![The ending from 33FPS=J=](img/bb/ending_us.png)

Typed in Mesen (RAM read back after END; the cards show the island map and the Panel Shop's GOLD): every Atomic Punk
code on the GameFAQs page, its US and "EU" lists alike, loads the islands and gold it decodes to. Two entries there are
misprints: `6M71L2B` has 7 characters, and `35QQB6CA` an A the grid doesn't have. The page's labels ("Hevol
Completed" and so on) name the last island its contributor cleared; the codes hold every island cleared so far.

## Game B (Bomber Man): NES Bomberman's code

Game B is a port of NES Bomberman, and its ENTER SECRET CODE screen is NES Bomberman's code system unchanged: the
letter chain v[k] = (l[k] + l[k-1] + 7) & 15 (`$02:451D`) and the same sum checks. `tools/nes1/password.mjs` covers it.

Bomber Boy's letters are NES Bomberman's (`ABCDEFGHIJKLMNOP` / `AOFKCPGELBHMJDNI`). Atomic Punk's table (`$02:44D5`)
is `0BCD1FGH2JKLMN3P` / `03FKCPG1LBHMJDN2`: the same letters with **A, E, I and O shown as 0, 1, 2 and 3**. So any NES
Bomberman code works on Atomic Punk with those four letters swapped.

Only the RAM moved: stage `$C40B`, bombs `$C402`, fire `$C403`, speed `$C404`, wall pass / flame pass / detonator
`$C406`-`$C408`. Typed in Mesen and read back: `BOHIDJFEKJGKEFOLFHAC` (Bomber Boy) and `B3H2DJF1KJGK1F3LFH0C`
(Atomic Punk) both start stage 50 with 10 bombs, fire 5 and every power-up, and `NM2HPPBPC0FH0BDPCPCH` (Atomic Punk)
stage 1 with 10 bombs, fire 5 and speed. The 20th letter submits the code.

## Button codes

- **Sound test** (Known): on Game A's stage select, choose MY TOWN with A + B + Select + Right held, and keep them held
  through the fade. `$00:2A95` checks for exactly that combination (`$17`) and jumps to the sound test (`$03:471A`).
  Typed in Mesen on both carts. ![Sound test](img/bb/sound_test_us.png)
- No password check reads the joypad, so no code needs buttons held while it is entered.

## Text

- ★ **TYUUSUU**: Panel Select (`$00:30DA`) and the round results (`$00:35B5`) name the island from a second list
  (`$00:3630`, names `$3642`): CUOLECE, WINDRIA, THULIA, HEVOL, **TYUUSUU**, JAGORAZ, GRAD, FARIA, WATHER. The map uses
  the first list (`$00:0F79`), where island 4 is MY TOWN. My Town has no rounds (choosing it opens the Panel Shop), so
  TYUUSUU never shows. With `$C0EA` = 4 poked as Panel Select opens it reads TYUUSUU 1/0 (both carts, Mesen).
  ![JAGORAZ, and TYUUSUU forced](img/bb/tyuusuu_panel_select.png)
- ★ **HATISUKE**, a 10th panel. The panel tables have 10 entries: names (`$00:301F`: ELIXER, BOMB UP, FIRE UP,
  SPEED UP, REMOCON, WALLPASS, BOMBPASS, TIMER, FIREPASS, HATISUKE), prices (`$00:1CEC`, stored negated: 100, 50, 50,
  20, 30, 50, 40, 50, 100, **200**) and the island each one waits for (`$00:335B`, from REMOCON on). The shop's BUY
  cursor wraps after 9 (`$00:2E18`), and HATISUKE's mask is 0, so it would show ??? anyway. A round's panel comes
  from the jump table `$01:49D4`, which points at the stubs for panels 0-8 but not at the one for 9 (`$01:4A44`,
  Bomber Boy `$01:4A29`, both unreferenced). SELL and Panel Select step through 10 slots (`$00:2E0F`). So nothing
  gives it, and it does nothing: the round setup (`$00:0827`) counts panels 1-3 (bombs, fire, speed) and flags 4-8
  (REMOCON to FIREPASS), ELIXER is used on death, and nothing checks 9; after a round `$00:0924` removes it like the
  other one-round panels. Pointing the shop's lookups at slot 9 in Mesen draws PRICE = 200, EFFECT = HATISUKE (both
  carts); put in the inventory (`$C4C0` = 9) and equipped, it shows as a ? icon and the round starts with the same
  bombs, fire, speed and flags as with no panel.
  ![HATISUKE in the shop](img/bb/hatisuke_shop.png)
- The other strings belong to screens normal play reaches: menus, map, shop, the sound test and Game B's code screen
  were read in Mesen data logs; the round results, game over, Game B's bonus stage and the staff roll weren't reached
  in those runs (the staff roll shows in the ending above).
  VS MODE's strings (bank 4: PANEL MODE, POWERFUL MODE, HOW MANY TIMES, VS MODE NOT READY) belong to the link-cable
  game below.
- ★ **VS MODE over the link cable, played.** VS MODE (`$04:4000`) turns on the serial interrupt; the side that presses
  Start first sends `$E0` and expects `$EF` (`$04:4744`, `$46C7-$46E9`, `$FFA0` = 2 marks the master), any other byte
  gives VS.MODE NOT READY (`$4D4A`). The settings go across at `$47B4`, then the pads are swapped every frame (`$4792`
  → `$4752`, partner in `$FF8C`/`$FF8D`). In Mesen with a scripted partner on the serial port it plays through:
  handshake, settings, READY, a 2-player battle, the 1 WIN MATCH tally. ![VS MODE](img/bb/vs_mode_link.png)

## Hidden-content sweep

Atomic Punk, with `tools/gbsweep.py` on Mesen code/data logs from 20 runs: title and attract, a new game, every
island picked in turn from a save with islands `$5A` (not each checked to reach a round), the Panel Shop, passwords and the ending, the sound test, Game B
(several stages), game over and the VS MODE menu. 20,616 bytes ran as code.

- **Dead code** (`disasm/bb/dead_us.txt`): branch-reachable never-run 2,219 bytes, dead 4,883, no reference 14; 85
  orphan candidates, mostly data. The largest pieces are VS MODE's link-cable game in bank 4 (it needs a second Game
  Boy) and branches of play the bot didn't hit. A round is won on the exit with no enemies left (`$00:0B8E`, bit 4 of
  `$FFA2`): the results (`$00:33A6`) tally TIME, BLOCK and GOLD into gold and score. An island's last round leads to
  the rescue scene (`$00:3CB9`, THANK YOU! KID!). `$00:10B0` is the enemy movement dispatcher (enemy type & `$3F`,
  called per enemy from `$00:152F`); all 12 handlers run in ordinary rounds. Start in the Panel Shop opens YOUR
  PANELS (`$00:2B13`), a list of the panels you own.
- ★ **A password nobody sees.** Before the rescue scene (not on Faria) the game adds the owned panels' prices to the
  gold, as game over does, writes a CONTINUE password into the screen map at `$9C0A` and puts the gold back. That
  map is never displayed and is wiped before the next screen. Game over shows a password, and so does Select on
  the island map (PASSWORD: under the map; seen in Mesen). After clearing
  Jagoraz with 300 gold and 600 in panels it held 6L1PLRCW (Bomber Boy 6J1MJOBS): Jagoraz cleared, 900 gold.
- **Unset flags** (`disasm/bb/flags_us.txt`): only bank 7's sound-driver fields and two VS MODE bytes written by
  untraced bank 4 code. Nothing that looks like a debug switch. A write-logging run (6,000 frames of play in Game A and Game B on both carts, then each
  read-but-unwritten byte forced in a stage) found no byte that is read and never written.
- **Input codes** (`disasm/bb/pad_us.txt`): menus, movement, the shop, the sound test's selector, the high-score
  check and the sound test code above. No other button combination.

## Dynablaster (Europe)

The European cart is Atomic Punk renamed (header `DYNABLASTER`, old licensee `$01` for Atomic Punk's `$18`). Aligned
with Atomic Punk, banks 0, 1, 3, 4 and 7 differ only in the name, the year and pointers; banks 5 and 6 hold the new
title graphics (`$05:7307-$7A6D`, `$06:5705-$77FC`); bank 2 has 21 bytes inserted at `$02:451D`, which moves Game B's
letter chain to `$02:4532` and shifts the rest of the bank.

- **Codes**: the Game A grid (`$01:46EB`), its codec (`$01:44B2`) and Game B's letters (`$02:44D5`,
  `0BCD1FGH2JKLMN3P`) are Atomic Punk's at the same addresses, so **every Atomic Punk code works unchanged** and
  Bomber Boy's don't.
- **Text**: DYNABLASTER on the title (with ™), the sound test, the VS MODE menu and the staff roll. The title reads
  ©1990 HUDSON SOFT, LICENSED TO NINTENDO (Atomic Punk: ©1991, LICENSED BY), and so does the ending's copyright line.
- ★ **A dead lookup**: the 21 inserted bytes (`$02:451D`) search Game B's letter table for the character in A and
  return its place. Nothing calls or points at it, and in Mesen it never ran while Game B codes were typed.
- Checked in Mesen (DMG model, one batch run with `tools/bb/lib.lua`): the 16 Atomic Punk Game A codes in the code
  list load the islands and gold they decode to, `33FPS=J=` plays the ending, `L62QTG6S` gives ERROR !!, Game B's
  `B3H2DJF1KJGK1F3LFH0C` starts stage 50 with 10 bombs, fire 5 and every power-up and `NM2HPPBPC0FH0BDPCPCH` stage 1
  with 10 bombs, fire 5 and speed, and the sound test opens from MY TOWN with A + B + Select + Right held (`$03:471A`
  ran). The panel, island-name and sound-driver bytes behind the notes on TYUUSUU, HATISUKE, the hidden password
  and the unused sounds are Atomic Punk's.

![Dynablaster title](img/bb/title_eu.png)

Logo: `docs/img/logos/bb_eu.png`.

## Unused sounds

- ★ Music goes through `$0475` (`$FFBE`), effects through `$0480` (`$FFC0`) and `$1931`. Tune 04 is never requested (the
  island table `$02B8` covers 0B-13); only the stage-select sound test plays it. That test is music only, so effects
  02, 06, 07, 0C, 0E, 11 and 16-19, also never requested, can't be heard at all: 02 a held tone, the rest 0.1-0.9 s
  (06/07 and 0C/0E are pairs at different pitches). Same in Bomber Boy.

## ★ Unused text, translated

The game's text is Latin letters in every version, so its Japanese is romanised, in Kunrei spelling (ti = chi,
tyu = chu). Two words in the tables above are Japanese; neither reaches the screen.

| Address | Text | Translation | Why it's unused |
|---|---|---|---|
| ★ New `$00:3642`, entry 4 | TYUUSUU | ちゅうすう (中枢), "the hub, the nerve centre" | the map reads the first list, where island 4 is MY TOWN, which has no rounds |
| ★ New `$00:301F`, entry 9 | HATISUKE | はちすけ, Hachisuke, the name of Hudson's bee mascot | nothing gives panel 9 and nothing tests it |
