# Saturn Bomberman (Sega Saturn, 1996): codes and secrets

Normal Game (five worlds), Master Game and Battle for up to ten players with two multitaps. Read from the discs'
programs and run in BizHawk (Saturn core); addresses are the Japanese disc's, the others are named where they differ.
Each run was made once.

Prior art: the GameFAQs "Saturn Bomberman" cheats page, a page on the game's debug material and a second page on its
prototype (all in `res/`: the title and Battle codes, Night Sky, the 10 AM lives, the clean pause, the unused スカ
item and Tyra sprites). Marks: ★ **New** (in none of them), **Known**.

| Disc | Header |
|---|---|
| Saturn Bomberman (Japan) | `T-14302G` V1.000 1996-05-31 |
| Saturn Bomberman (Japan), earlier master | `T-14302G` V1.000 1996-03-22 |
| Saturn Bomberman (USA) | `MK-81070` V1.003 1997-05-12 |
| Saturn Bomberman (Europe) | `MK-81070` V1.000 1997-02-28 |
| Saturn Bomberman (Japan) (SegaNet) | `T-14305G` V1.001 1996-08-09 |
| Bomberman SS (Japan) | `T-14302G` V1.000 1996-05-31 |

![Title screen](img/ssb/title.png) ![Title screen (Japan)](img/ssb/title_jp.png)

## How the game is laid out

- The disc holds `0KRNL.BIN` (the program, 768 KB, loaded at `0600A000` in Japan, `06006000` in the US and Europe),
  `PROGRAM.BIN` (13 MB of data and code overlays), three Cinepak movies `BOMSS1-3.CPK` and the voice clips
  `M_*.AIF`.
- Controller: held `0600A070` (US and Europe `06006096`), pressed `0600A08A`.
- Unlock word `060C1D78` (US `060C1040`, Europe `060C0BA0`): the title code in bits 4-6, the two Battle bombers `10`
  (US and Europe `04`), the sky select `01`, the night sky `02` and `100`.
- Lives `060C1376`, stage timer `060C1D38` (frames), player 1 at `060D6BF8`: fire `+34`, bombs `+3E`, abilities `+40`.

## ★ Debug mode

A word at `060BE208` (US `060BD4AC`, Europe `060BD00C`, SegaNet disc `060BF36C`) turns on debug mode. The main
program (`0KRNL.BIN`) only ever writes 0 to it, at boot and when the fifth pad on the second multitap holds L, and no
button code sets it; the code overlays in `PROGRAM.BIN` were not read.
Held at 1 (Action Replay `160BE208 0001`):

- The title menu gains TEST OPTION. ![060BE208 = 0001 (16-bit): the title menu and TEST OPTION (Japan)](img/ssb/test_option.png) ![Europe](img/ssb/test_option_eu.png)
- TEST OPTION: CPK PLAYER (the three movies), AIF PLAYER (every voice clip), SE TEST (SOUND EFFECT TEST, effect and CD
  track numbers) and ENDING. ![TEST OPTION: CPK PLAYER, AIF PLAYER, SE TEST, ENDING: the three players](img/ssb/test_players.png)
- Normal Game opens NORMAL STAGE SELECT (worlds 1-5) and NORMAL AREA SELECT (areas 1-10). World 5, area 10 is the
  final boss ship. World 1 has 7 areas (the seventh its boss); its slots 8-10 point at an empty routine and stay black.
  ![Debug mode: NORMAL STAGE SELECT and AREA SELECT: the two menus and world 5, area 10](img/ssb/stage_select.png)
- ★ World 3, area 10 has routines of its own although world 3 plays 9 areas: it starts as ステージ 3-? with a 99:00 clock
  on a mine scene that repeats, with the player parked off-screen and no exit: an unfinished scene. Only the debug select
  writes area 10; every world 3 exit leads to world 4. ![Debug mode: world 3, area 10: the banner and the mine](img/ssb/world3_area10.png)
- Master Game opens MASTER STAGE SELECT (stages 1-20). ![Debug mode: MASTER STAGE SELECT: Japan](img/ssb/master_select.png)
- In play, Y gives full power, X invincibility and Z toggles a movement flag. The fifth pad on the second multitap
  drives a readout ("MIKAMI DEBUG BY MIKAMI.DEB", "OKEYA ROOM"), object and sprite viewers and a 10000-point
  popup. ![Debug mode: Y, X and Z in play: the readout in play and on the area select](img/ssb/debug_overlay.png) The object viewer (B on that pad, then X; Y and Z turn its pages) lists sprite
  fields in Japan; the US and SegaNet programs list the computer players' AI fields instead (AIM, GATNUM, BOMESC, CALDIR).

Other debug text in the program: MASTER MODE JADGMENT, OPENNING BLOCK, NORMAL1-5 BLOCK, BATTLE1 BLOCK, TOTAL VOLUME /
SEQ VOLUME / CDDA VOLUME, ENEMY COLOR FULL!, DUMMY_DATA. Played on the Japanese and European discs, and the Master stage select on the SegaNet disc.

## Title codes (Known)

Hold the buttons while PRESS START BUTTON shows. The game checks the held buttons against a table (`060B61E8`) for an
exact match, plays a chime and keeps the code, so the buttons can be let go before Start.

| Buttons | Effect |
|---|---|
| ★ X+Y+Z | cancels a code |
| L+R+A+Up-Left | world 1 at full power |
| L+R+B+Up-Left | world 2 |
| L+R+C+Up-Right | world 3 |
| L+R+X+Up-Right | world 4 |
| L+R+Y+Up | world 5 |
| L+R+Z+Down | the ending |

Full power is 10 bombs, full fire, Power Glove, Kick and Line Bomb. ![Hold L+R+A+Up-Left on the title: world 1](img/ssb/world1.png) ![Hold L+R+C+Up-Right on the title: world 3](img/ssb/world3.png) ★ In Japan codes 1, 3 and 5
also set the bit that opens the two hidden Battle bombers (read from the flag word, not from the Battle screen); the US
and European programs check another bit for the bombers. ![Hold L+R+B+Up-Left on the title: world 2](img/ssb/world2.png) ![Hold L+R+X+Up-Right on the title: world 4](img/ssb/world4.png)

## Battle (Known)

- L+R alone for 60 frames on the first Battle screen: 12 bombers instead of 10. ![Hold L+R on the first Battle screen: the bomber screen after the code](img/ssb/battle_unlock.png)
- X+Y+Z alone for over 60 frames on the stage select, then Up and Down: three variants of each stage. The stage
  select changes its sky; in a match the variant picks the layout, and stages 3, 4 and 8 get other blocks and hazards.
  ![Hold X+Y+Z on the battle stage select, then Up or Down: the three variants of STAGE 1](img/ssb/weather.png) ![Battle layout](img/ssb/battle_layout.png)
- Japan only: Start pressed 12-16 times a second, over 80 presses, on Options gives a fourth variant at night and the
  sky select without the hold. The US and European programs have no such check, but there
  X+Y+Z on the stage select already gives the night: after the hold, US `0602E084` and Europe `0602DC54` set both `01`
  and `02` (Japan `060314B8` sets only `01`). Played on the European disc: Down went through four variants, the last at
  night. ![Europe: hold X+Y+Z on the stage select, then Down: the night variant](img/ssb/night_sky_eu.png) Played from Options into a match
  with no memory writes: the night shows on the stage select only, and the match keeps the usual colours.

## Other codes (Known)

- 6 lives when the Saturn clock's hour is 10. ![Start a game when the Saturn clock reads 10 AM: the 6 on the heart](img/ssb/lives6.png)
- Pause, then X+Y+Z, hides the pause text. ![Pause, then hold X+Y+Z: paused, and with X+Y+Z held](img/ssb/clean_pause.png)
- L+R gets off a Tyra. With a wall behind, the rider hops up and lands back on after 56 frames; L+R 4 to 36 frames
  before a blast saves rider and Tyra. There are no invincibility frames: the hop itself is what spares them.
  ![L+R while riding a Tyra, with a wall behind: the hop over the blast, and back on](img/ssb/tyra_hop.png)
- A+B+C+Start resets.

## Cheats

| Effect | Japan | US | Europe |
|---|---|---|---|
| 9 lives | `360C1376 0009` | `360C063E 0009` | `360C019E 0009` |
| Clock held at one minute | `160C1D3A 0E10` | `160C1002 0E10` | `160C0B62 0E10` |
| 10 bombs | `160D6C36 000A` | `160D5F6E 000A` | `160D5ACE 000A` |
| Full fire | `160D6C2C 0010` | `160D5F64 0010` | `160D5AC4 0010` |
| Abilities | `160D6C38 1723` | `160D5F70 1723` | `160D5AD0 1723` |
| Invincible | `360D6BFC 0021` + `160D6C1E 7530` | `360D5F34 0021` + `160D5F56 7530` | `360D5A94 0021` + `160D5AB6 7530` |
| Debug mode | `160BE208 0001` | `160BD4AC 0001` | `160BD00C 0001` |

Written as Action Replay codes and held every frame in BizHawk (lives and clock on the US and European discs,
invincibility on the Japanese one); the other US and European lines are worked out from their programs. None was run
on an Action Replay. ![060C1376 = 09: US](img/ssb/cheat_lives.png) ![060C1D38 = 00000E10 (32-bit): US](img/ssb/cheat_clock.png)

## ★ The SegaNet disc

The disc listed as the SegaNet edition (header BOMBERMAN SS XBAND) boots, with no modem, to a title of its own,
にこボンピック96, with no Normal or Battle menu: Start goes straight into a Master Game stage. Its loader starts the XBAND program, and the game program adds the
XBAND link code and the text MASTER-X; its program has no CPK PLAYER, AIF PLAYER, SE TEST or ENDING text. Its Master
Game is one stage (a clear sets the stage number to 20), with a new bonus table of 800, 500, 200 and 100 points, and it
saves to its own file, `BOMBERSS_06`. The retail title menu, OPTION and TEST OPTION remain in the program with nothing
calling them. The debug word opens its Master stage select too. ![にこボンピック96: the title and a stage](img/ssb/seganet.png)
![The debug word opens its Master stage select too](img/ssb/seganet_master_select.png)

## ★ The 1996-03-22 disc

The disc listed as a Japanese demo is a full Japanese master dated 1996-03-22, with the same product number. Every file
matches the retail disc except 176 bytes of CD-status code in `0KRNL.BIN`; it shows the retail title and the codes work.

## ★ Bomberman SS

An earlier build titled BOMBERMAN SS. Its header is the retail one, but its program is older than the 1996-03-22
disc's: a fixed 120-frame wait where that disc polls the CD status, and no SBL 2.10 library (1996-02-01). It has no
build date of its own. It plays the retail disc's music tracks. It boots through the HUDSON GROUP
logo and the opening movie to its own title, and Normal Game, Battle and Master Game all start. No time limit or demo
text was found; long play was not run. ![No time limit or demo text was found; long play was not run](img/ssb/title_ss.png)

- TEST OPTION is always on the title menu, and it adds BACKUP DATA. ![TEST OPTION (Bomberman SS): the title menu and TEST OPTION](img/ssb/ss_test_option.png)
- Debug word `060C1464` (Action Replay `160C1464 0001`): the Normal area and Master stage selects and the MIKAMI DEBUG
  readout. ![060C1464 = 0001 (16-bit): the three selects](img/ssb/ss_stage_select.png)
- A stage editor, gone from the release. In debug mode, C on the fifth pad of the second multitap opens OKEYA ROOM,
  which switches EDIT, SAVE and LOAD and picks the device (MAIN UNIT or CURTRIDGE) and file (BOMBERMANSS, BOMBER_NRM,
  BOMBER_MST). With EDIT on, each area that is not a boss area opens in EDIT MODE: a readout of stage, area, cursor and
  enemy entries, with A to place an enemy, R and L to change its type, X+Y+Z to clear, B for UNIT MODE and ITEM MODE,
  and Start to play. SAVE and LOAD write and read the 0x2068-byte layout in backup memory at the area's end and start;
  each switches itself off after one use. Played with the pad's reads pointed at pad 1. Played too, with the
  switches set in memory: four enemies placed in 1-1 were saved when the area ended, and after a fresh boot LOAD
  put them back at 1-1's start. ![Played too, with the switches set in memory: four enemies placed in 1-1 were saved when the area ended, and after a fresh boot LOAD put…](img/ssb/ss_editor_save_load.png) Master Game stages open in their own editor
  (MASTER STAGE n, TOTAL ENTRY n / 16). ![Master Game stages open in their own editor (MASTER STAGE n, TOTAL ENTRY n / 16)](img/ssb/ss_master_editor.png) ![Debug mode: C on the fifth pad of the second multitap: OKEYA ROOM, EDIT MODE and ITEM MODE](img/ssb/ss_editor.png)
- BACKUP DATA: DATA SAVE writes the layout as BOMBERMANSS, stamped with the console clock; DUMMY FILL fills backup
  memory; DUMP ADR prints `SV 060F6A20 @2068`, a save-memory line for the developers' debugger. DATA LOAD reads the
  chosen file into the editor's tables, so the next game plays the saved layout. ![DATA LOAD reads the chosen file into the editor's tables, so the next game plays the saved layout](img/ssb/ss_data_load.png)
  CPK PLAYER, AIF PLAYER (all 20 clips, `M_087` too), SE TEST and ENDING work as on the release.
  ![CPK PLAYER, AIF PLAYER (all 20 clips, M_087 too), SE TEST and ENDING work as on the release](img/ssb/ss_players.png)
  ![TEST OPTION > BACKUP DATA (Bomberman SS): BACKUP DATA and DUMP ADR](img/ssb/ss_backup.png)
- Title codes: worlds 1-5 and X+Y+Z, but no ending code; L+R+Y+Up starts at ステージ 5-1. The Battle codes are in the
  program but were not played.
- 4 lives at 10 AM (the release gives 6). ![Start a game when the Saturn clock reads 10 AM (Bomberman SS): 4 lives at 10 AM, 3 at another hour](img/ssb/ss_lives.png)
- Same five worlds, area counts and 20 Master stages as the release. About 1560 of the release's 3931 functions differ.

## Unused

- The item panels: during normal play the game loads 32 item panels into sprite memory, and the first four slots hold
  the same placeholder reading スカ (Known). It is in every version. It is the panel of item kinds 1D to 20, which no stage's
  item list uses; with a memory write it shows up in play. Picking it up only removes it: the pick-up routine
  (`06025634`) has effects for kinds 01 to 1C only.
  ![Item panels](img/ssb/item_panels.png) ![スカ: the panel uncovered, and closer](img/ssb/suka_play.png)
- ★ A Battle record screen with nothing calling it (Japan only): per player, TOTAL BATTLES, WIN - LOSE - DRAW with a
  percentage, YOU KILLED PLAYERS against each player and YOU DEAD BY YOUR BOMB. Battle still keeps the counts.

## ★ Leftover build text

`PROGRAM.BIN` carries about 210 KB of Hudson's files in its padding, in every version: the sound makefile and the
script naming all 16 music tracks (CDDA_TITLE, CDDA_STAGE1-5, CDDA_MASTER_GOOD, CDDA_MASTER_BAD...) and 20 voice clips
(M_087 is clip 19), a header naming 514 functions (bomber_ufo_catcher, ufo_doll_entry, the thira_ functions for the Tyra,
normal_area3_6_entry, master_jadge_), and animation numbers.

## Versions and regions

- The US and European discs skip the Hudson logo at power-on (Known). The US disc first loads the NetLink web browser
  (435 KB); when its modem check fails it starts the game. Its `NETLINK` folder holds 374 files: `NETLINK.HTM`, a menu
  with Traditional, QuickLink and NetLink Zone, the browser's registration pages and manual, and at least 43 GIFs no file
  names. ![NETLINK folder: those two](img/ssb/netlink_gifs.png)
- ★ The US `XBAND\THEME00` holds 18 English XBAND screens; `BGLIST00.TXT` names 12, and ACCOUNT, INTERNET, MAILLIST,
  MAKEMAIL, READMAIL and STATS appear in no list. ![XBAND\THEME00: STATS, INTERNET, MAKEMAIL and READMAIL](img/ssb/xband_unused.png)
- ★ Europe has no browser, `NETLINK` or `XBAND` folder, but its `PROGRAM.BIN` keeps the US `xband1` block byte for byte,
  and its link mode word `060C0608` is tested in about 30 places and only ever set to 0.
- The world and boss names are pictures, not text: ヒゲヒゲワールド / Amusement World, ムジョー ワールド /
  Mr.Meanie's Future World, ムジョー / Mr.MEANIE and the rest (Known). Europe uses the US pictures. ★ They show in two
  places. From world 2 on, the area map lets the cursor go one step before area 1, to a node named after the world;
  confirming opens どのステージに いどうする? (Enter which world?), a select of every world reached so far, to play
  from an earlier one. ![Area map: past area 1, in world 2 or later: worlds 3, 2 and 1 in the select, Japan above US](img/ssb/world_select.png)
  In world 5 the cursor starts on 5-2: Up, then Left reaches ムジョー ワールド. ![In world 5 the cursor starts on 5-2: Up, then Left reaches ムジョー ワールド](img/ssb/world_select_4_5.png)
  And a boss area's node reads ボス ステージ, and the area opens with ボス <name> スタート for each of the seven
  bosses: キャッスルジョー, コワガイガー, ロディオン, エッグバードン, 伝説魔神, ムジョー and Dr.メカード (US and
  Europe: BOSS Mr.MEANIE START and the rest). ![Boss node](img/ssb/boss_node.png) ![Boss banner](img/ssb/boss_banner.png)
  ![Boss banners](img/ssb/boss_banners.png) ![Boss banner last](img/ssb/boss_banner_last.png) ![Boss banner (Japan) (US)](img/ssb/boss_banner_jp_us.png)
  ![World and boss names: world 1, world 5 and the last boss, Japan above US](img/ssb/name_banners.png)
- The US ending leaves out the Japanese cast card (Known). ![Ending credits: Japan and US at the same frame](img/ssb/credits_cast.png)
- `M_087.AIF` (2.9 seconds) is on the Japanese discs only; AIF PLAYER lists it. It is the uncut title voice, "Bomberman S S"
  (Known): the title music (CD track 2) holds only its first 1.2 seconds, 7.6 s in, and the two "S" after it match nowhere.
  The English discs have their own title voices.
- Europe's three movies differ from the others in size.

## ★ Unused text, translated

Found by a Shift-JIS and EUC-JP scan of the files of all five discs, then checked for loaders in `0KRNL.BIN`.
Addresses are Japan RAM (kernel base `0600A000`) unless named. The US and European kernels keep the half-width kana
lines in Japanese.

| Address | Text | Translation | Why it's unused |
|---|---|---|---|
| ★ New `060B2910`-`060B29D0` (Bomberman SS `060B59C4`) | ｾﾂｿﾞｸ ｻﾚﾃ ｵﾘﾏｾﾝ / ｼｮｷｶ ｻﾚﾃ ｵﾘﾏｾﾝ / ｶｷｺﾐ ｷﾝｼ ｼﾞｮｳﾀｲ ﾃﾞｽ / ﾖｳﾘｮｳ ｶﾞ ﾀﾘﾏｾﾝ | Not connected / Not initialised (not formatted) / Write-protected / Not enough capacity | loaded only by the OKEYA ROOM switch screen (`0600C6C0`), reached from the debug-menu table; only in debug mode |
| ★ New, same block | ﾎｿﾞﾝ ｶﾉｳ ﾃﾞｽ / ﾃﾞｰﾀ ｶﾞ ｿﾝｻﾞｲ ｼﾏｽ / ｺﾉ ﾃﾞｰﾀ ﾊ ｼﾖｳ ﾌｶﾉｳ | Can be saved / The data exists / This data cannot be used | same; only in debug mode |
| ★ New, same block | ｿｳﾁ ｶﾞ ｲｼﾞｮｳﾃﾞｽ / ﾐｶｸﾆﾝ ｴﾗｰ | The device is faulty / Unidentified error (未確認エラー) | same; only in debug mode |
| ★ New `060B3068`-`060B31F0` (loaded at `06046228`) | ﾀﾞﾐｰﾃﾞｰﾀﾅﾉ | "It's dummy data, y'know" (ダミーデータなの), the comment of the DUMMY_DATA file | written only by DUMMY FILL in TEST OPTION > BACKUP DATA; only in debug mode |
| ★ New SegaNet disc, `XBAND\DRAMDB.BIN` `0x116D4` (EUC-JP) | Kon's secret dialog: a-button - スペース  b-button - 削除   c-button - 入力  x-button - あ/ア/A y-button - は→ば  z-button - は→ぱ  start button - アドレス帳 | Kon's secret dialog: A - space, B - delete, C - enter, X - hiragana/katakana/alphabet, Y - add voicing mark (ha -> ba), Z - add half-voicing mark (ha -> pa), Start - address book | help for the XBAND client's kana keyboard; the client code was not traced, so whether a key opens it is not known |
| Known item panel, kinds 1D-20 | スカ | "Dud", a blank, as on a losing lottery ticket | no stage's item list uses kinds 1D-20 |

## Open

- The US and European banners for the bosses other than Mr.MEANIE.
- The スカ pick-up sound, which is read from past the end of the sound table.
