# Super Bomberman: Panic Bomber W (Super Famicom, Japan, 1995): passwords

Read from the ROM and checked in Mesen 2. The cart is SA-1 (map mode `$23`): the game's variables live in the SA-1's
I-RAM (`$00:3000-$37FF`), not in work RAM. Prior art: the GameFAQs "Super Bomberman: Panic Bomber W" page (in `res/`).
Marks: ★ **New**, **Known**.

| Dump | Header title | MD5 |
|---|---|---|
| Super Bomberman - Panic Bomber W (Japan) | `PANIC BOMBER WORLD` | `cc9c8195b55b94e075c771ca1628cbc8` |

![Title](img/pbw/title.png)

## The password

ストーリーモード → パスワード: four digits (Up raises a digit, Right moves on), then A. The code is looked up in a list
of 4-digit records at file `$4AB5` (`$00:CAB5`), one row of 8 per difficulty:

| Difficulty | Round 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Easiest | `0001` | `1706` | `2158` | `7839` | `0285` | `1694` |
| Easy | `0002` | `3248` | `2516` | `0927` | `1439` | `6218` |
| Normal | `0003` | `7154` | `1386` | `2473` | `4890` | `3105` |
| Hard | `0004` | `5746` | `9510` | `4715` | `6532` | `1974` |
| Hardest | `0005` | `9650` | `3825` | `7431` | `5792` | `0819` |

- Each row ends with its round-1 code twice more; the Hardest row's last slots hold the character codes (`1993`,
  `5656`, `8111`, `4622`) and the L+R codes (`2200`, `4404`, `3445`, `0901`, `5963`).
- Every round code was typed in Mesen and starts its round. The round-1 codes `0001`-`0005` are not on GameFAQs;
  the rest of its list is complete and correct.
- The character codes are taken (the screen returns to the Story menu), and in a new Story game the falling pieces
  become baby Bombermen, balloons, Funya or Takahashi Meijin (watched in Mesen).
- With L and R held, typed in Mesen: `3445` sound test, `0901` stage select, `5963` the ending; `2200` and `4404` are
  taken (their rule changes, bombs exploding at once and four bombs to clear a line, are GameFAQs'). Without L and R
  the cheats are refused.

## ★ Warning screens

The boot code (`$80:E54B`) checks the console before the title. On a PAL console (`$213F` bit 4) it shows "This Game
pak is not designed for your SUPER FAMICOM or SUPER NES." on a yellow screen; with a SNES Mouse in either port (device
ID 1) it shows "You can not use a mouse with this Game." Both seen in Mesen (region PAL; a mouse in port 2). A patch at
file `$6585` (`D0` → `80`) skips the check. ![PAL](img/pbw/pal_warning.png) ![Mouse](img/pbw/mouse_warning.png)

The character-swap codes set `$37CC` to 1-4; its table (`$80:8D93`) has two more slots, which give a black or garbled
board. Table slots 6-7 of each row and the last `0005` repeat earlier codes, so they can never be reached.

The PC Engine Super CD-ROM² version ([Bomberman: Panic Bomber](pbcd.md), 1994) has no password: it saves to the System Card's
backup memory instead. Its Story mode goes straight to the difficulty choice; the save routine near the start of the
data track calls the System Card's backup-memory functions with the file name `P.BOMBER` and a 166-byte buffer, and
after one boot in Mesen the backup memory holds that file.

## Hidden-content sweep

Mesen code/data logs from 18 runs (attract, Story from the start and from `0819`, forced Story wins, VS for 2, 3 and 4
players, Options, every code, the ending, two random-input runs); the SA-1's code is in the log too (its reset vector
`$00:8517` is set at `$80:84B8`). 56,737 bytes ran as code; a static trace with SA-1 banking finds 67,503.

- ★ **STAGE CLEAR.** Every Story win calls `$82:C897` (`$81:81A9`), and its first instruction is `BRL` to its own `RTL`.
  The skipped body shows two pages from tilemaps `$EE` and `$EF`, used nowhere else: STAGE CLEAR with CLEAR BONUS and
  TIME BONUS, then SCORE and TOTAL, each waiting for a button. Nothing writes the numbers, so they read 00000000. With
  the `BRL` NOPed (file `$14897`: `82 2A 01` → `EA EA EA`) the game hangs on a black screen in the object task's RAM
  routines; NOPing their two calls as well (`$10038` `22 21 00 7F`, `$10048` `22 72 00 7F` → `EA EA EA EA`) shows both
  pages, and the next opponent's intro follows as normal (Mesen, after a forced win, `$7E:009B` = 1).
  ![STAGE CLEAR, pages 1 and 2](img/pbw/stage_clear.png)
- ★ **L or R + d-pad scrolls the menu background.** `$80:D61D`, run every frame by the menu loop (`$80:D588`): with L or
  R held, the d-pad moves the scroll of the pattern behind the menu (`$70E7`, `$70EB`) by 4 a frame (read back in
  Mesen: 128 → 208 after 20 frames of L+Right).
- **Reached with pokes:** the VS match-decided CONTINUE? (`$81:85C8`) and set results (`$80:9714`: VICTORY!, and ★ in
  2P, where a set takes 10 match wins, a 名人 stamp by the winner), Story GAME OVER after declining to continue
  (`$80:9D9B`), and opponent attacks 4, 5, 7 and 9 of `$81:F49E` (picked as random & 15, so just rare; 7 sends
  tumbling Bombermen, 9 raises a row of stones; what 4 and 5 do wasn't clear). ★ Slots 6 and 12 (`$81:F5C7`,
  `$81:F699`) are bare RTS, yet random & 15 can pick them; their aftermath (`$81:AE27`) sets a 60-frame timer and
  writes `$0A0A` to the target's `$0E`/`$10`: probably two cut attacks. Attack 1 swaps left and right (`$81:AD03`).
  ★ Big chains: table `$81:EAA9` has five board effects (the chain value minus `$37F8`); play only reaches the first,
  the others (a purple swirl, a storm cloud, an ocean wave, yellow Bombermen) take much longer chains. Forced in Mesen.
  ![Chain effects 1-4](img/pbw/chain_effects.png) ★ Bonus stage `$12` (`$82:D4CD`) is a
  surprise match against Shadow Bomber. ![2P VICTORY! with 名人](img/pbw/vs_meijin.png)
  ![Shadow Bomber cuts into the intro](img/pbw/shadow_bomber.png)
- **Never run, input codes, unset flags:** see the sections below.
- **Tables:** every menu's item count matches its table; stage numbers `$00-$10` are Story, `$11-$12` the bonus
  stages, `$13-$15` VS. No unused entry beyond the character-swap slots above.

## Unused graphics

- ★ **Tilemap `$84`, a second ending sky.** Tilemaps load through `$00:AAC1` from the table at `$C2:0000`
  (LZ-compressed, 8 KB window). None of the 98 load sites, by immediate or through the id tables (`$80:E1CF`,
  `$81:CEDC`, `$81:E596`, `$82:D52E-$82:D76B`), gives `$84` (`$C2:88A7`). It is the right half of the sunset sky with a
  slanted left edge and no sun, sharing 157 of 171 tiles with the used sky (`$83`). Its palette group (2) holds
  another graphic's colours on that screen; drawn with the clouds' group 7 (a guess) it is a plain sunset:
  ![Tilemap $84](img/pbw/unused_ending_sky.png)
- Graphics `$E7`, tilemap `$87` and entry 1 of the second tilemap table (`$C3:F000`) are referenced nowhere but
  blank. Tilemap `$0B` (a 5-tile repeating backdrop) is referenced nowhere; its tile set wasn't found.

## Unused sounds

- ★ Effects go through `$82:C22F`; its calls and the table `$82:BFFB` give 02, 07-0B, 0D-10, 12-18 and 1A-23. Effects
  0C and 11 (the sound test's EFFECT 3 and 8) are never requested: a tiny quiet blip and a low thud. Every tune
  (`$82:C508`) and voice (`$82:C1E4`) is used.

## ★ Debug: the demo recorder

The attract "how to play" demo (落ちてくるボンバーマンを+キーとボタンで操作します。) has a recording mode. Its player
step (`$81:FDAF`) tests `$00AB` at `$81:FDB2`; the game only ever writes 0 there (`$80:87B4`).

- With 0 it plays the recorded pad data (`$00:EC33`).
- Set, it runs `$00:EC80`: it reads the pad word `$0047`, keeps the two rotate buttons (masks `$A7`/`$A9`, from
  CONTROLLER TYPE) as bits `$10`/`$20` and the d-pad as the low nibble, and writes run-length bytes through the
  pointer `[$AD]` (a value byte, then a count byte with bit 7 set).
- The demo init (`$00:EC20`) points `[$AD]` at the ROM data (`$00:ED08`), so the recorder only worked when pointed at RAM.
- Forced in Mesen at `$00:EC31` (`$00AB` = 1, `[$AD]` = `$7F:F000`), pad 1 held Left: the pieces go to the left wall
  instead of the middle, and `$7F:F000-$7F:F029` fill with run-length bytes. Start still ends the demo.
  ![The demo driven by pad 1](img/pbw/demo_recorder.png)
- A longer recording (pad 1: Left, B taps, Right, Down, A taps, Left) came to 66 bytes, `$7F:F000-$7F:F041`. One
  step is one call of the player step, every 2 frames (the demo loop `$81:FD4F` waits two frames a pass). A run of 1
  is a bare value byte, a run of exactly 2 the value written twice, a longer run a count byte `$80` + (run − 1),
  at most `$FF` (a longer run starts again with its value). B and Y are stored as `$20`, A and X as `$10`.

Playback has no switch of its own: it is the normal attract demo. With `$00AB` = 0 the player step reads its pad data
through `[$AD]` (`$00:EC33`), and the demo init always points `[$AD]` at `$00:ED08`, so a recording plays back when
its bytes are where `[$AD]` points. Both ways were tried from a reset, with no input and the demo left to start by
itself:

- the 66 bytes written over the ROM data at `$00:ED08` (file `$6D08`): the plain attract demo plays the recording;
- `[$AD]` = `$7F:F000` at `$00:EC31` and the bytes copied to `$7F:F000` at the first `$00:EC33` call (the game
  overwrites `$7F:F000` between `$00:EC20` and that first read).

Both repeat the run frame for frame: the read pointer `[$AD]`, the player steps and the board match the recording at
every frame from 0 to 320, and the screens at demo frames 300 to 1000 are pixel-identical.
![The unchanged demo, the recording and both playbacks at demo frame 600](img/pbw/demo_playback.png)

## ★ Cheat codes (Game Genie)

Mesen's Pro Action Replay codes don't write the SA-1's I-RAM (`0037CC02` and `0137CC02` left the pieces alone), so these
are Game Genie ROM patches. Each was tested in Mesen's cheat engine on the unpatched ROM, from a reset. The stage and
piece codes patch the round-1 password handler (`$00:CBD5`) and were tested with password `0003`; a new game without a
password was not checked. All in `pbw_codes.json` (`section: "cheat"`).

| Code | Patch (file) | Effect | Check |
|---|---|---|---|
| `DDA5-6DA4` | `$4A73`: `06` → `00` | the L+R codes work without L and R | `3445` with no button held opens the sound test; refused without the code |
| `DEA3-A764` | `$4BEE`: `00` → `0F` | `0001`-`0005` start at Story stage `$0F` (`$3484`) | SPACE, なまえ バグラー |
| `FDA3-A764` | `$4BEE`: `00` → `10` | `0001`-`0005` start at stage `$10`, the last one | SPACE, スペースボンバー (???) |
| `DFA2-AF64` | `$4BD6`: `00` → `01` | pieces are Funya from round 1 | `$37CC` = 1, seen on the board |
| `D4A2-AF64` | `$4BD6`: `00` → `02` | pieces are balloons | `$37CC` = 2, seen |
| `D7A2-AF64` | `$4BD6`: `00` → `03` | pieces are Takahashi Meijin | `$37CC` = 3, seen |
| `D0A2-AF64` | `$4BD6`: `00` → `04` | pieces are baby Bombermen | `$37CC` = 4, seen |
| `D4A3-A4D4` | `$4BE8`: `03` → `02` | two same-coloured heads in a line clear instead of three, on player 1's board | player 1's count 2, the COM's 3; runs of 2 cleared, none without the code |

Without the piece codes, a round password resets `$37CC` to 0, so the character passwords only last until one is typed.

`D4A3-A4D4` changes the `LDA #$0003` that the round-1 password handler stores in `$37C4`. A board's set-up
(`$81:BFEA`) copies `$37C4` into its clear count `$C5,X`, and the line check (`$81:95EA`, run on the SA-1) clears a
line of same-coloured heads when it reaches that count. In Story only player 1's board takes `$37C4`; the COM's
board gets 3 (`$81:BFF3`). With the same input, 9 runs of 2 cleared with the code and none without. `$37C4` is I-RAM
and keeps the value through a soft reset: with the code removed and the console reset, a 4-player VS still gave all
four boards 2 (in VS every board takes `$37C4`). Only three places write `$37C4`: the power-on defaults (`$80:86E0`,
3), this round-1 password handler (3, or 2 with the code) and another password entry (`$80:CC8E`, 4). A new game
without a password writes nothing and uses what is there, so the code only acts once 0003 (or another round-1
password) has been entered. On power-on the game finds RAM without its signature (a copy of the ROM title at
`$00:37A0`) and `$80:8666` writes the defaults, so a power cycle brings back 3; a reset keeps the 2. So the way to
get two-head clears in VS is: code on, password 0003, then reset (or leave Story) and start a VS match. Every board
then clears pairs; one 4-player match gave 30 two-head clears and 1 of three.
![Two-head clears on all four boards in a 4-player VS](img/pbw/two_head_clear_vs.png)
![D4A3-A4D4: two white heads in player 1's board clear](img/pbw/cheat_d4a3_a4d4_two_heads_clear.png)

Open:
- Other stages through the `$4BEE` byte, and the bonus stages `$11`/`$12`, were not tried.

## ★ Dead code

Union of about 40 Mesen code/data logs (64,406 bytes of code) against 117 candidate blocks: 36 never ran. Besides the
warm boot `$80:805F`, STAGE CLEAR and the attacks and chain effects above, these have no reference of any kind:

| Address | What it does |
|---|---|
| `$81:8D6B`, `$81:8D76`, `$81:8DB0`, `$81:8DBB` | ★ four debug hex printers: each writes the word at `$34` as 4 hex digits into the BG1 buffer `$7E:0928`, at two screen positions in each of two fonts (tables `$81:AB79`, `$81:BEDC`). Most likely a removed CPU-time meter (below) |
| `$81:A3E2`, `$81:A417`, `$81:A443` | ★ add to a two-word base-100 counter at `$5C,X`/`$5E,X` per player, and a decimal splitter; nothing else touches it. Probably a cut score |
| `$80:D8A0` | ★ a near copy of the text drawer `$80:D827`; `$80:D79C`, `$80:D7D8` are two more tilemap writers beside it |
| `$80:8375` | a second SPC700 upload routine; the game loads its driver through another |
| `$80:82C3`, `$80:8314` | two more "call the SA-1" wrappers |
| `$80:DA9F`, `$80:DAF5`, `$80:DB3E`, `$80:DB77` | brightness fade steps on `$0096` |
| `$80:A1E5`, `$80:A311`, `$80:A344`, `$80:A37D`, `$80:AA8B` | DMA and table helpers |
| `$81:F0DD`, `$81:A376`, `$81:A37A`, `$81:9A3E` | small board helpers |

Reached only from code that never ran: the demo recorder `$00:EC80` (Debug) and the COM routine `$81:DB87` / strategy
`$81:D9AA` (Unset flags).

★ **The hex printers, forced.** In Mesen a call to all four was patched in before each board's per-frame pad step
(`$81:BF40`), so they ran every frame:

- `$81:8D6B` writes row 7, columns 14-17, and `$81:8D76` the same digits one row lower, with the font at `$81:AB79`;
- `$81:8DB0` and `$81:8DBB` write rows 2 and 3, columns 2-5, with the font at `$81:BEDC`.

Only one pair is readable on a screen, as each layout loads one font set (the same switch the live digit drawer
`$81:A3B4` uses, the high byte of `$349C`). In Story and the how-to-play demo the middle pair shows clean digits
between the boards and the top-left pair is a red block; in the 4-player VS the top-left pair is clean and the middle
pair comes out as striped tiles.

`$34`/`$35` are written in one place, inside the frame wait (`$80:828A`): when the CPU gets there before the NMI, it
latches the PPU counters and stores the dot (`$213C`) in `$34` and the scanline (`$213D`) in `$35`, low bytes. So
the four digits are the scanline and dot at which the frame's work was done (85C9, C277, ...), and they change every
frame. That makes it most likely a CPU-time meter; the reading is from the code, the screens only show the digits
changing.
![The hex printers forced: Story (middle pair) and 4-player VS (top-left pair)](img/pbw/hex_printers.png)

## ★ Unset flags

| Flag | Tested at | Written | What it does |
|---|---|---|---|
| `$00AB` | `$81:FDB2` | only 0 (`$80:87B4`) | ★ the demo recorder (Debug) |
| `$349E` | `$81:D978`, `$81:DA0C`, `$81:DA43`, `$81:DAE2`, `$81:DB1A` | only 0 (`$80:8772`) | ★ in the COM's placement search: 0 tries the next rule when a search fails; set, the COM would give up and keep its target |

Not flags: `$0051-$0057` (pads 1-4 in a match), `$020D` (a sound-driver value), `$2300`/`$2301` (SA-1 status),
`$3000`, `$3002`, `$3203` (written by the SA-1). `$37C0`, `$37C6` and `$37E8` are set at boot and never read by
address, but the boot block at `$37A0-` is also read as a block.

Open:
- `$349E` and the COM strategy `$81:D9AA` were not forced.

## Input codes

Nothing new: the only held-button test is L+R on the password (`$80:CA69`), besides the L/R menu scroll and Start ending
the demo. The demo recorder reads pad 1 but needs `$00AB` set.

## Text

The only text table is the strings drawn by `$80:D827` (8×16 font through the map `$80:D9D9`). All are used:

| Address | Text | Shown |
|---|---|---|
| `$80:CA17` | OK! | after a right password |
| `$80:CA22` | ERROR!! (blinks with the blanks at `$80:CA2D`) | after a wrong one |
| `$80:C77E` | three header glyphs | the VS WIN MATCH screen |
| `$80:CEE6`-`$80:D16B` | EASIEST ... HARDEST, STEREO / MONO, NORMAL / DOKURO, TYPE A / TYPE B, COM / OFF | Options and VS |

Everything else (menus, the opponents' intro lines, the demo text) is tile graphics. Other ASCII: the header title and
the multitap BIOS banner only.

Open:
- `$80:C77E` was not isolated on screen.

## RAM that matters

I-RAM (`$00:3000-$37FF`, shared by both CPUs):

| Address | Meaning |
|---|---|
| `$37EA`, `$37EC`, `$37EE`, `$37F0` | the four password digits (compared at `$80:CA3E`) |
| `$3484` | Story stage `0-$10` (round r starts at 3·(r−1)); `$3490` holds a bonus stage (`$11`/`$12`) to play next |
| `$37CE` | difficulty 0-4 (Easiest-Hardest) |
| `$37CC` | falling pieces: 0 Bombermen, 1 Funya, 2 balloons, 3 Takahashi Meijin, 4 baby Bombermen |
| `$37C4` | same-coloured heads in a line to clear (3; `4404` sets 4) |
| `$37F6`, `$37F8` | fuse and chain thresholds (5/6; `2200` sets 1/2); `$37F8` also offsets the chain effects |
| `$37D0` | CONTROLLER TYPE A/B |
| `$37D4`, `$37F4` | BOSS BATTLE NORMAL/DOKURO, SOUND STEREO/MONO |
| `$37CA` | VS match wins needed |
| `$3130` | player 1's work block (`+$64` chain value, `+$81` attack trigger, `+$BB` attack type) |
| `$349E` | the COM "give up" flag, never set |

Work RAM:

| Address | Meaning |
|---|---|
| `$0041`, `$0043` | pad 1 held, new presses |
| `$009B` | match result: 0 running, 1 or 2 the winning side |
| `$00AB`, `$00AD` | the demo record flag and pad-data pointer |
| `$70E7`, `$70EB` | menu backdrop scroll |
