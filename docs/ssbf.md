# Saturn Bomberman Fight!! (Sega Saturn, 1997): codes and secrets

A 3D Battle game for up to four players (a multitap), with Story Mode, Survival and fifteen fighters. Read from the
discs' programs and run in BizHawk (Saturn core); addresses are the full game's, with the demo's given where they differ.

No reference pages were saved for this game, so nothing here is marked Known or New.

| Disc | Header |
|---|---|
| Saturn Bomberman Fight!! (Japan) | `T-14321G` V1.000 1997-10-27 |
| Saturn Bomberman Fight!! (Japan) (Demo) | `6106801` V0.300 1997-10-30 (体験版) |

![Title screen](img/ssbf/title.png) ![Title screen (demo)](img/ssbf/title_demo.png)

## How the game is laid out

- `0BOM2.BIN` (the main program, at `06004000`) loads one of 16 scene programs at `06070000`: TIT (title), PLS (player
  select), VS (match), VIC (win), NUKI, SRNK, HUD, END1, the reward scenes RVIC, RVDENTA, RVPUIPUI, RVRAGI and others.
- Pads at `0605DD20`, 8 bytes per pad (held `+2`, newly pressed `+6`). Up to four standard pads through a multitap; the
  analog pad and the mouse are not accepted.
- Save block `06041FD0` (demo `06041F30`): `+1` Deral, `+2` the costumes (high nibble Mami, low nibble Lewisia), `+3` the
  Survival reward.
- Streams: `S00` (boot) and `S01` (title), `S03` (the Battle win screen, read from `P_P` because the voices loaded
  just before leave that folder current), `S04`-`S15` in the reward scenes, `S16`-`S30` one ending per fighter, `S43`
  the staff roll, movies `M00`-`M04`. `S02` and `S31`-`S42` are named but neither on the disc nor asked for.
- Fighters: Shirobon, Kurobon, Hany, Kotetsu, Bagura, 12-go, G.Bomber, Pegy, Rajibon, Puipui, Mami, Lewisia, Denta, Pump,
  and Deral once unlocked.

## Secrets

- Mami's and Lewisia's alternate costumes: hold X+Y+Z while confirming their handicap. Earned by finishing Story Mode
  with that character on RANK HARD, TIME 60, no continue. ![Hold X+Y+Z while confirming Mami's or Lewisia's handicap: Mami and Lewisia, as normal and with X+Y+Z](img/ssbf/costumes.png)
  Earned by play with each: after the clear, X+Y+Z on the Battle select. ![Earned by play with each: after the clear, X+Y+Z on the Battle select](img/ssbf/costume_earned.png)
- A hidden picture menu: hold Up+Left+R+X as Puipui's reward scene loads (every second straight Battle win with
  Puipui). MAMI, LEWICIA and TWO SHOT, full-screen pictures. ![Hold Up+Left+R+X as Puipui's reward scene loads: the menu and the two-shot picture](img/ssbf/puipui_gallery.png)
- Win streaks: the same character winning in a row plays a reward from the second straight win, then every one to
  three wins: Puipui's forest game,
  Kotetsu's and Deral's movies, scenes for Rajibon and Denta, a shared one for the rest. ![Win Battle matches in a row with one character: Puipui's forest game](img/ssbf/puipui_forest.png) ![Shirobon wins twice in a row: the shared reward scene](img/ssbf/streak_shirobon.png)
  - Kotetsu, at 2, 4 and 6 wins: a samurai film in the style of an old silent movie, 風来坊 月影の剣 (The Drifter: Sword
    of the Moonlight), one part longer each time. ![The title, part two and the end](img/ssbf/streak_kotetsu.png)
  - Deral, at 3: a movie of the metal fighter blown to pieces, which melt together and form again. ![Deral's movie](img/ssbf/streak_deral.png)
  - Rajibon, at 3: a drive around a race track. ![Rajibon on the track](img/ssbf/streak_rajibon.png)
  - Denta, at 3: a red sunset. ![Denta at sunset](img/ssbf/streak_denta.png)
- Deral: clear Story Mode on NORMAL or HARD. ![Clear Story Mode on NORMAL or HARD: the select screen without and with Deral](img/ssbf/deral.png) Each fighter's clear ends on a picture of
  their own and the staff roll. ![Finish Story Mode: Shirobon's and Mami's endings](img/ssbf/story_endings.png)
- Survival: 50 straight wins with the handicap at 1 or lower end the run on a 50人抜き result and a picture of Mami
  and Lewisia, and set a flag. ![Survival: 50 straight wins with the handicap at 1 or lower end the run on a 50人抜き result and a picture of Mami and Lewisia, and set a flag](img/ssbf/survival_50.png) From then on, C pressed with L+R held fills the special
  gauge at once (`060802BC`) and the fighter lifts a giant bomb; how to throw it was not found.
  ![Win 50 Survival matches in a row with the handicap lowered: C alone, and C with L+R held](img/ssbf/survival_giant_bomb.png)
- The save file's comment follows progress: ﾌｧｲﾄｫ---!! at first, then ﾃﾞﾗﾙOKﾖﾝ!!, ｻﾊﾞｲﾊﾞﾙﾏﾝ!, ｵｸｻﾏﾊﾚｳｨｼｱ, ｵｺﾁｬﾏﾏﾐｯﾁｭ, and
  ﾏﾐﾄﾚｳｨﾅｶﾖｼ with both costumes.
- A+B+C+Start resets. Up+Right+X+Z held at the end of a movie sends two sound commands that reload
  sound effect 0 and mixer 0, which the title already uses: the title's picture and sound came out identical.

The title screen has no button codes, and no debug or test mode was found: no flag the program only ever clears gates
anything, and no debug text is on the disc. The Saturn's clock is read only to date the save file.

## Demo CD

The 体験版 disc boots to the same title with a 体験版 tag. Its menu lets only BATTLE MODE and HOW TO PLAY be chosen, but
Story Mode, Survival and Option are all there and run when the cursor is set in memory. It never loads or saves, always
plays battle music 4 after a match, and has 5 music tracks against 16. ![Title menu (demo): the demo's menu, and its Story Mode running](img/ssbf/demo_menu.png)

## Unused

- `VIMCHR.BIN`, `VIMMDL.BIN`, `VIMMOR.BIN`: a model set nothing loads (monitor screens, a visor stripe, a yellow B
  emblem), the oldest files on the discs (1997-06-30). ![VIMCHR.BIN, VIMMDL.BIN, VIMMOR.BIN: the texture file read as raw 32-pixel-wide images, not the model as drawn](img/ssbf/vim_textures.png)
- `MP00CHR.BIN`: grass textures nothing loads. ![MP00CHR.BIN: the file read as raw images](img/ssbf/mp00_textures.png)
- `NUKI.BIN` holds 50 seven-letter Mac and PC words (POWERPC, COPLAND, MKLINUX, STVJOBS, GERBILS, MENUBAR...) read one
  letter at a time by scene 7 (NUKI), which follows each Survival win with 継続中! N人抜き over a picture. That scene
  picks a word at random and starts its letters below the screen; over 50 wins no word was seen.
- The sound files are archives that keep their build times, 1997-08-16 to 1997-10-04.

## Cheats

| Effect | Full game | Demo |
|---|---|---|
| Deral selectable | `36041FD1 0001` | `36041F31 0001` |
| Both costumes earned | `36041FD2 00FF` | `36041F32 00FF` |

Held every frame in BizHawk on the full game; not run on an Action Replay. No lives, timer or power-up cheat was found.

## ★ Unused text, translated

The save-file comments of Secrets above, in `0BOM2.BIN` (retail file `0x32870`-`0x328AC`, RAM `06036870`; demo
`0x327D0`-`0x3280C`). The game writes one as the comment of SBOMBERMANF and never draws it, so they are seen only in
the Saturn's memory manager. The demo never saves, yet keeps the same table.

| Address | Text | Translation | Why it's unused |
|---|---|---|---|
| ★ New `06036870`-`060368AC` | ｵｸｻﾏﾊﾚｳｨｼｱ | My wife is Lewisia (奥さまはレウィシア, a pun on 奥さまは魔女 "My wife is a witch", the Japanese title of Bewitched; Lewisia's costume earned) | seen only in the memory manager; unused in the demo |
| ★ New, same table | ｵｺﾁｬﾏﾏﾐｯﾁｭ | Little kiddie Mamicchu (おこちゃま "little kid" + a baby-talk nickname for Mami; Mami's costume earned) | same |
| ★ New, same table | ﾏﾐﾄﾚｳｨﾅｶﾖｼ | Mami and Lewi, best friends (both costumes) | same |
| ★ New, same table | ﾌｧｲﾄｫ---!! | Fiiight---!! (a drawn-out cheer; the first comment) | same |
| ★ New, same table | ﾃﾞﾗﾙOKﾖﾝ!! | Deral's OK now!! (よん is a playful よ; Deral earned) | same |
| ★ New, same table | ｻﾊﾞｲﾊﾞﾙﾏﾝ! | Survival Man! (50 straight Survival wins) | same |

## Open

- Whether the NUKI words ever come on screen; how the Survival giant bomb is thrown.
