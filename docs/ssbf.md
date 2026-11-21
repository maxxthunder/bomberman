# Saturn Bomberman Fight!! (Sega Saturn, 1997): codes and secrets

A 3D Battle game for up to four players (a multitap), with Story Mode, Survival and fifteen fighters. Read from the
discs' programs and run in BizHawk (Saturn core); addresses are the full game's, with the demo's given where they differ.

No reference pages were saved for this game, so nothing here is marked Known or New.

| Disc | Header |
|---|---|
| Saturn Bomberman Fight!! (Japan) | `T-14321G` V1.000 1997-10-27 |
| Saturn Bomberman Fight!! (Japan) (Demo) | `6106801` V0.300 1997-10-30 (体験版) |

![](img/ssbf/title.png) ![](img/ssbf/title_demo.png)

## How the game is laid out

- `0BOM2.BIN` (the main program, at `06004000`) loads one of 16 scene programs at `06070000`: TIT (title), PLS (player
  select), VS (match), VIC (win), NUKI, SRNK, HUD, END1, the reward scenes RVIC, RVDENTA, RVPUIPUI, RVRAGI and others.
- Pads at `0605DD20`, 8 bytes per pad (held `+2`, newly pressed `+6`). Up to four standard pads through a multitap; the
  analog pad and the mouse are not accepted.
- Save block `06041FD0` (demo `06041F30`): `+1` Deral, `+2` the costumes (high nibble Mami, low nibble Lewisia), `+3` the
  Survival reward.
- Fighters: Shirobon, Kurobon, Hany, Kotetsu, Bagura, 12-go, G.Bomber, Pegy, Rajibon, Puipui, Mami, Lewisia, Denta, Pump,
  and Deral once unlocked.

## Secrets

- Mami's and Lewisia's alternate costumes: hold X+Y+Z while confirming their handicap. Earned by finishing Story Mode
  with that character on RANK HARD, TIME 60, no continue. ![](img/ssbf/costumes.png)
- A hidden picture menu: hold Up+Left+R+X as Puipui's reward scene loads (every second straight Battle win with
  Puipui). MAMI, LEWICIA and TWO SHOT, full-screen pictures. ![](img/ssbf/puipui_gallery.png)
- Win streaks: the same character winning in a row plays a reward every one to three wins: Puipui's forest game,
  Kotetsu's and Deral's movies, scenes for Rajibon and Denta, a shared one for the rest. ![](img/ssbf/puipui_forest.png)
- Deral: clear Story Mode on NORMAL or HARD. ![](img/ssbf/deral.png)
- Survival: more than 49 wins with the handicap lowered sets a flag for an L+R power boost; no effect was seen.
- The save file's comment follows progress: ﾌｧｲﾄｫ---!! at first, then ﾃﾞﾗﾙOKﾖﾝ!!, ｻﾊﾞｲﾊﾞﾙﾏﾝ!, ｵｸｻﾏﾊﾚｳｨｼｱ, ｵｺﾁｬﾏﾏﾐｯﾁｭ, and
  ﾏﾐﾄﾚｳｨﾅｶﾖｼ with both costumes.
- A+B+C+Start resets. Up+Right+X+Z held at the end of a movie sends two sound commands; what they do was not seen.

The title screen has no button codes, and no debug or test mode was found: no flag the program only ever clears gates
anything, and no debug text is on the disc. The Saturn's clock is read only to date the save file.

## Demo CD

The 体験版 disc boots to the same title with a 体験版 tag. Its menu lets only BATTLE MODE and HOW TO PLAY be chosen, but
Story Mode, Survival and Option are all there and run when the cursor is set in memory. It never loads or saves, always
plays battle music 4 after a match, and has 5 music tracks against 16. ![](img/ssbf/demo_menu.png)

## Unused

- `VIMCHR.BIN`, `VIMMDL.BIN`, `VIMMOR.BIN`: a model set nothing loads (monitor screens, a visor stripe, a yellow B
  emblem), the oldest files on the discs (1997-06-30). ![](img/ssbf/vim_textures.png)
- `MP00CHR.BIN`: grass textures nothing loads. ![](img/ssbf/mp00_textures.png)
- `P_P\S03.DAT`: a 7-second stream in the wrong folder; the stream list wants it in the root.
- `NUKI.BIN` holds 50 seven-letter Mac and PC words (POWERPC, COPLAND, MKLINUX, STVJOBS, GERBILS, MENUBAR...) read one
  letter at a time; where they are drawn was not seen.
- The sound files are archives that keep their build times, 1997-08-16 to 1997-10-04.

## Cheats

| Effect | Full game | Demo |
|---|---|---|
| Deral selectable | `36041FD1 0001` | `36041F31 0001` |
| Both costumes earned | `36041FD2 00FF` | `36041F32 00FF` |

Held every frame in BizHawk on the full game; not run on an Action Replay. No lives, timer or power-up cheat was found.

## Open

- The unlocks earned in play, rather than with their flags set.
- The Survival L+R reward, the movie-end Up+Right+X+Z, and where the NUKI words appear.
- What the VIM model is; which streams the program asks for.
