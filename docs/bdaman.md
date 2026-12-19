# Bomberman B-Daman (Super Famicom, Japan, 1996): secrets

Hudson's marble-shooting puzzle game. Everything here comes from the ROM and from Mesen 2 (headless test runner).
`$C0:xxxx` is file offset `xxxx` (HiROM); the code runs from the `$80`+ mirrors.

Prior art: the GameFAQs "Bomberman B-Daman" cheats page and a second page on the game's debug material (both in `res/`: the debug mode through a Pro
Action Replay code, its scene select and five tools, and the move-type flag; GameFAQs lists the Special and Survival
modes and the title changes). Marks: ★ **New** (in neither), **Known**.

![Title screen](img/bdaman/title.png) ![Title screen menu](img/bdaman/title_menu.png)

| Dump | Header | |
|---|---|---|
| Bomberman B-Daman (Japan).sfc | HiROM FastROM, ROM + RAM + battery, 1 MB, 8 KB SRAM, game code `AH9J`, maker `18` (Hudson) | checksum `$AB17`, good |

## The game

Hudson logo, the JBA (All Japan B-Daman Association) logo, an intro, then the title. The menu has NEW GAME, DUEL,
BATTLE, MY B-DAMAN, EDIT, RANKING and OPTION.

- **NEW GAME**: pick one of three save files, a B-Daman and a level. 10 levels of 10 stages; in each you slide left
  and right and fire one marble to blow up every bomb by chain reaction. All ten levels can be picked on a fresh
  save. A level ends with a score sheet, a save prompt, a rank certificate (認定証) and a ranking. Level 1 plays its
  stages in order; levels 2-10 draw a random order when they start (`$C1:C581`). The random generator starts at zero at
  power-on and moves only when called, so the first shuffled level after power-on is always 9, 3, 10, 8, 6, 1, 5, 7, 4, 2.
- **BATTLE**: 1 to 4 players, each MAN or COM, on a four-sided arena; pads 3-5 are read through a multitap on port 2
  (`$C0:8FFA`).
- **EDIT**: a stage editor (ORIGINAL STAGE 01: EDIT / 1P PLAY / 1P vs 2P / EXIT).
- **OPTION**: プレビュー ON/OFF, トライ 1-3, サウンド, BGM and SE tests, ALL CLEAR.

## No passwords: the save

Nothing in the scene list is a password screen. The game saves to battery RAM at `$30:6000-$7FFF`, valid when it
starts with `00 01 .. 0F` and `B_DAMAN Ver 0.1 ` and ends with `0F 0E .. 00` at `$30:7FF0` (`$C0:8A7D`); otherwise all
8 KB are cleared and defaults written. The copy lists at `$C0:8E07` give each of the three files a `$7A`-byte record
(`$30:60A4`, `$30:611E`, `$30:6198`); the best rank overall is `$30:628D`.

## ★ The debug mode

One ROM byte switches it off: `$80:8077` = 00 (file `$8077`). Game Genie **`DF65-4FAD`** sets it to 01. (`DF65-7FAD`,
the same byte in bank `$C0`, does not work: the reads go through bank `$80`.) Same inputs and frame in Mesen, without
and with the code: ![Turns on the debug mode left in the game: a scene select, five debug tools and a Select pause](img/bdaman/cheat_df65-4fad.png)

**Scene select.** Hold Start + Select on the Hudson logo, which sets `$1F5A` (`$C1:B4CD`; the game as sold does this
too, but nothing reads it). Then Start + Select held in any scene opens a list, "STAGE xx name" (`$83:8000`). A +1,
B -1, X +`$10`, Y -`$10`, Start runs the scene, L and R open two of the tools. Start + Select inside a scene comes back.
![Scene select: STAGE xx and the name of every scene in the game, 100 normal stages included](img/bdaman/debug_scene_select.png)

Scene names (table `$83:B19B`, half-width kana in the ROM):

| Scenes | Name |
|---|---|
| `00` | none: an empty wooden stage, where a PAL console boots |
| `01`, `05`, `90`, `91` | デュエル: キャラ セレクト, レベル センタク, セイセキ ハッピョウ, ショウハイ ハンテイ |
| `02`, `03` | ニンテイショウ チェック, ランキング チェック |
| `04`, `08`, `09` | オプション, ランキング, ニンテイショウ |
| `06`, `07`, `19`, `1D` | ノーマル: セイセキ ハッピョウ, レベル センタク, レベル ニンテイ, キャラ セレクト |
| `0A`, `0D`, `0E`, `1C` | ユウショウ ガメン (2P, 3P, 4P, 1P) |
| `0B`, `0C` | エディット モード, エディット プレイ ステージ |
| `0F`, `14`, `15`, `16`, `18` | COM レベル セッテイ, ルール セッテイ, ニンズウ セッテイ, スコアボード, キャラ セレクト (バトル) |
| `10`, `11`, `12` | ハドソン ロゴ, JBA, コンティニュー チェック |
| `13`, `17` | バトル ステージ, **バトル ステージ ソノ2** |
| `1A`, `1B`, `1E`, `1F` | ネーム エントリー, マイ ビーダマン, タイトル, カスタムパーツ セレクト |
| `20`-`83` | ノーマル ステージ 1-100 |
| `84`-`A3` | unnamed: attract demo stages (`84`-`88`), empty slots (`89`-`8F`), tutorial lessons (`92`, `94`-`98`), the intro (`93`), the ending and staff roll (`9A`, `9B`), the mouse warning (`9C`), the Special and ???? ends (`9D`, `A2`), the Survival select (`9E`) and others |
| `FB`-`FF` | the five tools below |

**The tools.**

| Scene | Tool | |
|---|---|---|
| `FB` (L) | BOMB ENTRY EDIT (`$83:A0AC`): a stage's bomb list | ![BOMB ENTRY EDIT: a stage's bomb list, one row a bomb](img/bdaman/debug_bomb_entry_edit.png) |
| `FC` (R) | MOVE TYPE EDIT (`$83:994A`): bomb movement scripts | ![MOVE TYPE EDIT: the bombs' movement scripts](img/bdaman/debug_move_type_edit.png) |
| `FD` | DEBUG MODE DATA SET (`$83:8571`): FLAG0-7 = `$1F4E-$1F55` as bits, DATAnn = the word at `$1F56 + 2n` | ![DEBUG MODE DATA SET: eight flag bytes as bits and 32 data words](img/bdaman/debug_mode_data.png) |
| `FE` | SOUND TEST (`$83:828B`): BGM NO, SE NO | ![SOUND TEST: BGM NO and SE NO](img/bdaman/debug_sound_test.png) |
| `FF` | EXPLOSIOIN PARAM. SET (sic, `$83:844B`): INIT, END, ADD, KEEP, SUB, HOLD, H ADD for small, middle and large blasts | ![EXPLOSIOIN PARAM. SET (sic): the size and timing of small, middle and large blasts](img/bdaman/debug_explosion_param.png) |

**Also behind the byte.** A new press of Select freezes the menu-type scenes listed at `$C0:84CA` until Start or
Select (`$C0:8493`; seen on the title). L + R + Select + Start jumps to the reset code (`$C0:8FDE`; read only).

**Debug flags.**

| Flag | Read at | Effect |
|---|---|---|
| `$1F4E` bit 0 (FLAG0) | `$C2:8F94`, `$C2:994A` | the stage editor shows a MOVE TYPE nn readout ![The stage editor shows a MOVE TYPE nn readout](img/bdaman/cheat_7e1f4e01.png) |
| `$1F50` bit 0 (FLAG2) | `$C1:D9A9`, `$C1:F4BF`, `$C2:DCF1` | Battle uses scene `$17`, Battle Stage 2, instead of `$13` (played in a real Battle) |

## ★ Battle Stage 2

バトル ステージ ソノ2 (scene `$17`) is a second battle arena: a grey cloudy floor with four coloured rails. The only
three stores of `$17` sit behind the `$1F50` test, and no code but the debug data page writes `$1F50`: with every row
of the Battle rules screen toggled, nothing wrote the flag bytes, and a write watch over a real Battle saw the game
never write `$1F50`. So the game as sold never picks it. With `$1F50` = 01 written on the character select, a Battle
started from the title menu loads it, plays out to the scoreboard and victory screen, and the next Battle loads it
again. ![The normal arena (left) and Battle Stage 2 (right)](img/bdaman/battle_stage_2.png)

## ★ トライ ∞

The Option screen's トライ (tries on each stage) has a fourth value, ∞, offered only when the best-rank byte `$0D83`
is 6 or more (`$C2:B020`, `$C2:B04A`); the stage-end code treats it as "retry until cleared" (`$C2:84E3`). With
`$0D83` = 6, Right cycles 2 → 3 → ∞ → 1; with 0 it cycles 2 → 3 → 1. Rank 6 is ハイパービーダー, a total of 9250 or
more (below).
![Second press of Right: without and with rank 6](img/bdaman/cheat_7e0d8306.png)

Played in Mesen, with the other 99 best scores written to memory and the last stage cleared with 100: a total of 9250
gave the ハイパービーダー certificate and rank 6 in the save (`$C1:B16E`), and after a reset トライ offered ∞. With 9249 the
rank was 5 and there was no ∞.
![A total of 9250: the rank 6 certificate, and トライ at ∞](img/bdaman/rank6_infinity.png)

## ★ Certificates, ranks and the extra modes

Each 10-stage Normal level ends with a certificate. Its rank is the total of the file's best scores on all 100 stages
(each at most 100, so 10000 in all) against a table (`$C1:BB22`, `$C1:BB4A`):

| Rank | Total | Name | Unlocks |
|---|---|---|---|
| 0 | under 3000 | ひよっこビーダー | |
| 1 | 3000 | みならいビーダー | |
| 2 | 6000 | ひとなみビーダー | |
| 3 | 8000 | チャレンジャービーダー | |
| 4 | 8500 | チャンピオンビーダー | title music BGM `16`, bronze title Bomberman, SPECIAL |
| 5 | 9000 | スーパービーダー | silver Bomberman with a green ball, SURVIVAL |
| 6 | 9250 | ハイパービーダー | red ball, トライ ∞ |
| 7 | 9500 | グレートビーダー | |
| 8 | 9800 | ドクター多摩野 | |
| 9 | 10000 | マスター攻略王 | gold Bomberman |

The best rank over all files is saved at `$30:628D` and copied to `$0D83` at boot; the title (`$C2:9DEA`, `$C2:9EBD`)
and the menu (`$C2:A477`) read it. Nothing checks that stages were cleared, only the total. Other save bytes: best
rank of each file `$30:6348+f`, certificates in each file `$30:6098+f`, certificates ever awarded `$30:6347`, best
Survival run `$30:6346`.

Shown by writing the save and resetting (ranks 0, 4, 5, 6 and 9), and by writing the stage scores before a
certificate: 8499 gave rank 3 and 8500 rank 4; all 100 at 100 gave rank 9 and, after a reset, the gold Bomberman with
SPECIAL and SURVIVAL. Played through: the last stage of level 1, with the other 99 best scores written to 100, gave
a 9900 certificate (rank 8) and the ending, and after a reset the silver Bomberman with a red ball, the title music
`16`, and SPECIAL and SURVIVAL. ![Played through: the last stage of level 1, with the other 99 best scores written to 100, gave a 9900 certificate (rank 8) and the ending…](img/bdaman/title_after_ending.png)
![Ranks 0, 4 and 5](img/bdaman/title_ranks_1.png) ![Ranks 6 and 9](img/bdaman/title_ranks_2.png)
![Certificates for 8499 and 8500](img/bdaman/certificate_edge.png) ![Rank 9, and the ranking](img/bdaman/certificate_ranks.png)

- **SPECIAL** (rank 4): pick a custom part, then a course of 10 stages drawn at random, never repeating; a failed
  stage is retried while tries remain. 45 stages are never picked (`$C2:AA91`). At the end (scene `$9D`) マスター攻略王
  gives the score and says パーツチェンジだ！ ("change parts!"), and the parts select opens on a new course: Special loops
  and has no ending. ![At the end (scene $9D) マスター攻略王 gives the score and says パーツチェンジだ！ ("change parts!"), and the parts select opens on a new course: Special…](img/bdaman/special_mode.png)
- **SURVIVAL** (rank 5): pick one of six B-Daman, then stages 1 to 100 in order, one try each; the best run is saved.
  At 100 the end screen reads マスター攻略王 and the menu cursor turns gold (shown by writing the count; the end screen
  was reached by a scene jump). ![Survival mode](img/bdaman/survival_mode.png) ![The menu's cursor ball turns gold](img/bdaman/gold_cursor.png)
- **????** (100 certificates ever): the same 100 stages in ten levels, with their own scores, level select, score
  sheet and a fourth save record, and a faster marble (shot-speed table `$C1:ACC0`: 32/64/1024 against Normal's
  24/32/512). From the same stage and firing frame the marble reached the bombs 8 frames sooner. Its end (scene
  `$A2`) gives the score, then its level sheet. ![The menu at rank 0, at rank 5, and with ????](img/bdaman/menu_entries.png)
  ![Its end (scene $A2) gives the score, then its level sheet](img/bdaman/question_mode.png) ![Normal (left) and ???? (right) at the same frame](img/bdaman/question_shot.png)
  ![The ends of Special and ????](img/bdaman/mode_ends.png)

GameFAQs gives the music and Special for over 800 on each of the 10 levels (8000, rank 3, which changes nothing),
silver, Special and Survival for clearing all 100 levels, and gold for 10000.

## ★ The ending

GameFAQs mentions an ending; when it plays is set at `$C2:BED4`. After a level's certificate, rank 9 always plays it,
and rank 7 or 8 plays it when that rank beats the best ending rank already seen (`$0D84`, saved at `$30:6345`, one
byte for all files). Scene `$9A` is a brick stage with four hiragana bombs, お し ま い ("the end"), then THANK YOU
FOR PLAYING!, a giant bomb and BGM `15`; the staff roll (`$9B`) follows, then a soft reset to the Hudson logo. Reached by
playing level 1's last stage with the controller after writing the other 99 best scores to 100.
![The 9900 certificate, おしまい, THANK YOU FOR PLAYING!, the staff roll](img/bdaman/ending.png)

## Region and mouse checks

- A PAL console boots into scene `$00`, an empty stage with nothing to hit (`$C0:80E8`). ![The game boots into an empty wooden stage with nothing to hit](img/bdaman/pal_boot.png)
- With a SNES Mouse plugged in, the game stops on "You can not use a mouse with this game." after the JBA logo.
  !["You can not use a mouse with this game."](img/bdaman/mouse_warning.png)

## Cheat codes

| Code | Effect | Check |
|---|---|---|
| Game Genie `DF65-4FAD` | the debug mode | Mesen cheat engine, off/on pair |
| PAR `7E0D85:03` | トライ ∞ | Mesen cheat engine: the Option screen reads ∞ ![トライ ∞: a failed stage is retried until you clear it](img/bdaman/cheat_7e0d8503.png) |
| PAR `7E0D83:06` | ∞ can be picked on the Option screen | RAM write in Mesen |
| PAR `7E1F4E:01` | MOVE TYPE readout in the stage editor | RAM write in Mesen |
| PAR `7E1F50:01` | Battle Stage 2 | RAM write in Mesen, a real Battle ![7E1F50:01: the same Battle without and with the code](img/bdaman/cheat_7e1f5001.png) |

Variables: `$117B` scene, `$0D80` level (0-9), `$0D99` position in the level, `$0D9A-$0DA3` the level's ten stage
numbers, `$0DA4-$0DAD` results, `$0D87` tries used, `$0D85` tries setting.

## Unused content

- The debug suite above, and Battle Stage 2.
- Screen set 4: background layout 4 (`$CA:1CA6`), graphics 4 (`$CD:3F17`, about 23 tiles of wooden border) and
  palette 4 (`$CD:DE48`). The resource directory at `$CD:0000` gives each of the 164 scenes a background, graphics
  and palette, and none uses 4. Background layout 13 (`$CA:70C9`) is unused too. The layouts could not be drawn
  correctly. ![Graphics 4 in palette 4](img/bdaman/unused_gfx_4.png)
- Songs `$0F`-`$14`: nothing requests them, only the debug sound test plays them; short jingles, and `$11`, `$12`
  and `$13` are identical.
- Scenes `$89`-`$8F`: empty slots with the stage descriptor but no bomb list; they show whatever the last scene left.
- Never read in any run, purpose unknown (probably animation frames): sprite tiles `$CB:1913-2612` and
  `$CB:8D93-D612`, a smoke-ring graphic at `$CB:DC47` that nothing points to, `$CC:3AC1-4A2C`, `$C8:F995-$C9:23FF`.
  A log of every byte read over the attract loop, all 100 stages, every debug scene, the sound tests, a Battle and
  the ending covered 755,199 of the 1,048,576 bytes.

## No button codes

Every read of the pad bytes in banks `C0`-`C4` was checked: the only compares of several buttons at once are Start +
Select (`$C0:820B`, `$C1:B4CD`) and L + R + Select + Start (`$C0:8FE0`). No input is compared against a table and
nothing counts presses, so there is no hidden title, menu or boot code.
- Sound driver credits at file `$4D58A`, never shown: "SFX SOUND DRIVER Ver 2.32 / 1993-96 Hudson Soft /
  Program : LU.Iwabuchi / Driver : Kazumi-TYPE / Note :".

## ★ Unused text, translated

The debug scene select's name table (`$83:B19B`, 3-byte pointers; each name is a length byte and half-width katakana).
Only the scene select prints these names, and it opens only when the debug byte `$80:8077` is 01; the game as sold
has 00. Scene numbers are the ones in the table above.

| Address | Text | Translation | Why it's unused |
|---|---|---|---|
| ★ New `$83:B461`, `$83:B489` (scenes `13`, `17`) | ﾊﾞﾄﾙ ｽﾃｰｼﾞ / ﾊﾞﾄﾙ ｽﾃｰｼﾞ ｿﾉ2 | Battle stage / Battle stage, part 2 | only in debug mode |
| ★ New `$83:B36F` | XXX ﾃｽﾄ | XXX test | no pointer to it, in the table or anywhere in the ROM |
| ★ New `$83:B377`, `$83:B3A8`, `$83:BA70`, `$83:BA83` (scenes `01`, `05`, `90`, `91`) | ｷｬﾗ ｾﾚｸﾄ (ﾃﾞｭｴﾙ) / ﾚﾍﾞﾙ ｾﾝﾀｸ(ﾃﾞｭｴﾙ) / ｾｲｾｷ ﾊｯﾋﾟｮｳ(ﾃﾞｭｴﾙ) / ｼｮｳﾊｲ ﾊﾝﾃｲ(ﾃﾞｭｴﾙ) | Character select (Duel) / Level choice (Duel) / Results announcement (Duel) / Win/loss judgement (Duel) | only in debug mode |
| ★ New `$83:B3B9`, `$83:B3CB`, `$83:B4A8`, `$83:B4DD` (scenes `06`, `07`, `19`, `1D`) | ｾｲｾｷ ﾊｯﾋﾟｮｳ(ﾉｰﾏﾙ) / ﾚﾍﾞﾙ ｾﾝﾀｸ(ﾉｰﾏﾙ) / ﾚﾍﾞﾙ ﾆﾝﾃｲ(ﾉｰﾏﾙ) / ｷｬﾗ ｾﾚｸﾄ (ﾉｰﾏﾙ) | Results announcement (Normal) / Level choice (Normal) / Level certification (Normal) / Character select (Normal) | only in debug mode |
| ★ New `$83:B388`, `$83:B395`, `$83:B3A1`, `$83:B3DB`, `$83:B3E2` (scenes `02`, `03`, `04`, `08`, `09`) | ﾆﾝﾃｲｼｮｳ ﾁｪｯｸ / ﾗﾝｷﾝｸﾞ ﾁｪｯｸ / ｵﾌﾟｼｮﾝ / ﾗﾝｷﾝｸﾞ / ﾆﾝﾃｲｼｮｳ | Certificate check / Ranking check / Option / Ranking / Certificate (認定証, the rank diploma) | only in debug mode |
| ★ New `$83:B3EA`, `$83:B418`, `$83:B428`, `$83:B4CD` (scenes `0A`, `0D`, `0E`, `1C`) | ﾕｳｼｮｳ ｶﾞﾒﾝ (2P) / ﾕｳｼｮｳ ｶﾞﾒﾝ (3P) / ﾕｳｼｮｳ ｶﾞﾒﾝ (4P) / ﾕｳｼｮｳ ｶﾞﾒﾝ (1P) | Winner screen (2P, 3P, 4P, 1P) | only in debug mode |
| ★ New `$83:B3FA`, `$83:B406` (scenes `0B`, `0C`) | ｴﾃﾞｨｯﾄ ﾓｰﾄﾞ / ｴﾃﾞｨｯﾄ ﾌﾟﾚｲ ｽﾃｰｼﾞ | Edit mode / Edit: play stage | only in debug mode |
| ★ New `$83:B438`, `$83:B46C`, `$83:B475`, `$83:B480`, `$83:B498` (scenes `0F`, `14`, `15`, `16`, `18`) | COM ﾚﾍﾞﾙ ｾｯﾃｲ / ﾙｰﾙ ｾｯﾃｲ / ﾆﾝｽﾞｳ ｾｯﾃｲ / ｽｺｱﾎﾞｰﾄﾞ / ｷｬﾗ ｾﾚｸﾄ (ﾊﾞﾄﾙ) | COM level setting / Rule setting / Number-of-players setting / Scoreboard / Character select (Battle) | only in debug mode |
| ★ New `$83:B446`, `$83:B450`, `$83:B454`, `$83:B4B8`, `$83:B4C2`, `$83:B4ED`, `$83:B4F2` (scenes `10`, `11`, `12`, `1A`, `1B`, `1E`, `1F`) | ﾊﾄﾞｿﾝ ﾛｺﾞ / JBA / ｺﾝﾃｨﾆｭｰ ﾁｪｯｸ / ﾈｰﾑ ｴﾝﾄﾘｰ / ﾏｲ ﾋﾞｰﾀﾞﾏﾝ / ﾀｲﾄﾙ / ｶｽﾀﾑﾊﾟｰﾂ ｾﾚｸﾄ | Hudson logo / JBA (the B-Daman association logo) / Continue check / Name entry / My B-Daman / Title / Custom parts select | only in debug mode |
| ★ New scenes `20`-`83` | ﾉｰﾏﾙ ｽﾃｰｼﾞ 1 .. 100 | Normal stage 1 .. 100 | only in debug mode |

## Open

- BGM `16` and songs `$0F`-`$14` by ear.
- Background layouts 4 and 13 drawn as they would look; what the never-read sprite data is for.
