# Bomberman Fantasy Race (PlayStation, 1998): codes and secrets

A racing game: six Bombermen riding Louies and Tirras over courses, with prize money to spend on items and partners.
Read from the discs' programs and run in BizHawk and DuckStation; addresses are the US version's, with Japan's
given where they differ.

Marked Known where a saved reference page lists it (the sixth partner of each kind, mirrored tracks, the ending, the
footstep code and 50 save files); everything else here is New.

| Disc | Program |
|---|---|
| Bomberman Fantasy Race (USA) | `SLUS_008.23`, 1999-03-01 (Atlus) |
| Bomberman Fantasy Race (Japan) | `SLPS_015.25`, 1998-06-14 |

![Title screen](img/bfr/title.png) ![Title screen (Japan)](img/bfr/title_jp.png)

## How the game is laid out

- One program and one data archive, `DRACE.BIN` (227 entries in the US, 214 in Japan), plus the music and movie
  streams `TITLE.STR`, `MAIN1.STR`, `OP.STR`, `ED.STR`, `RRED.STR` and, in the US only, the Atlus logo `LOGO.STR`.
- `SAFTY.BIN` is 31.7 MB of zeros, filler on both discs.
- No passwords: one memory card block (`BASLUS-00823SYSTEM`, Japan `BISLPS-01525SYSTEM`) and a replay file.
- Player 1's profile at `80148720` (Japan `80143758`): `+13` courses won, `+15` progress, `+16` partners owned,
  `+1C` money.
- All six riders can be picked on a new game; there is no hidden rider. ![All six riders can be picked on a new game; there is no hidden rider](img/bfr/riders.png)

## Pause codes

The pause menu checks a table of seven button sequences, but its loop stops after the first two:

- L1+L2+R1+R2 together hides the pause menu for a clean still; again brings it back. ![Pause in a race, then press L1+L2+R1+R2 together: the hidden menu, and the menu back after the second press](img/bfr/pause_hide.png)
- L1, L1, R1, R1, Down, Up changes the footstep sounds (Known).
- Cut: Up, Up, Down, Down, Left, Right, Left, Right (slow motion while R1 is held). ![Up, Up, Down, Down, Left, Right, Left, Right (pause): the two US runs at that frame, without and with the flag](img/bfr/slow_motion.png)
- Cut: Down, Down, Right, Up, Up, Left (every track handles like Bagular's snowfield). ![Down, Down, Right, Up, Up, Left (pause): the two runs at frame 1200, without and with the flag](img/bfr/snow_code.png)
  ![Cut: Down, Down, Right, Up, Up, Left (every track handles like Bagular's snowfield)](img/bfr/bagular_snowfield.png)
- Cut: Left, Left, Right, Right (nothing reads it).
- Cut: Down, Left, Up, Right twice (a drawing switch in the pause loop; nothing visible changed).
- Cut, US only: L1, R1, L2, R2 twice (an input recorder).

## Unlocks

- Each course after Bomber Circuit is opened with a one-time ticket bought on its detail box, up to 4600 GB for
  Bomber Castle.
- Winning all six courses adds Bomber Castle. ![Win all six courses: the course list on a new game, and with Bomber Castle](img/bfr/bomber_castle.png)
- The first Bomber Castle win skips the Bonus Game and saves; hold Down+L1+R1 from the finish to get it.
  ![Hold Down+L1+R1 as the first Bomber Castle win ends: without the hold, the save screen; with it, the Bonus Game on the Bomber Castle track](img/bfr/castle_bonus.png)
- After that win, Right on a course's box switches to the mirrored set (Known). ![Win Bomber Castle, then press Right on a course's box: the mirrored box, and the mirrored race](img/bfr/mirror.png)
- The first mirrored Bomber Castle win opens the ending: Select on PRESS START (Known). As White or Black Bomberman
  an extra movie, `RRED.STR`, follows the credits. ![Win the mirrored Bomber Castle, then press Select on the PRESS START screen: PRESS START after the win, and the credits](img/bfr/ending.png) ![See the ending as White or Black Bomberman: two of its frames](img/bfr/ending_extra.png)
- If Black Louie and King Tirra are owned at that win, Highway Star Road shows on the map whenever the purse holds
  100,000 GB, for a 100,000 GB ticket (Japan 5656). ![Win the mirrored Bomber Castle owning Black Louie and King Tirra, then carry 100,000 GB: R twice from Star Express with 99,999 and with…](img/bfr/highway_star_road.png)
- Partners are bought in the Stable; a new game has Green Louie and Tirra. The sixth of each kind, Black Louie
  (100,000 GB) and King Tirra (150,000 GB), can be picked only once the other five are owned (Known).
  ![All partners: the partner list on a new game, and with every partner, at King Tirra](img/bfr/partners.png) ![Own all five Louies (or all five Tirras): the two offers](img/bfr/stable_sixth.png)
- The title's backdrop is one of five picked by the purse: grey with 0 GB, gold with tens of thousands.
  ![The title's backdrop is one of five picked by the purse: grey with 0 GB, gold with tens of thousands](img/bfr/title_purse.png)
- Japan only: hold L1+L2+R1+R2+Select+Start and press Circle at Create Data for 50 save files (Known).
  ![Hold L1+L2+R1+R2+Select+Start and press Circle at "Create Data?" (Japan): the Japanese file list without and with the hold](img/bfr/saves50.png)

## Debug leftovers

- An item picker nothing calls: Square+Triangle steps through the 25 items, Triangle gives one.
  ![Debug item picker: item 19 dropped](img/bfr/item_picker.png)
- A free camera state nothing sets. ![801487F8 = 0009 (while paused, US): the view moved away from the rider](img/bfr/free_camera.png)
- Routines for a development kit's host link: one reads `data.txt`, one writes `log.bin`; nothing calls them.
- An uncalled object-count print (`ENT OBJ`) and other developer messages; no debug menu or stage select. The sound
  test is an ordinary option (OPTIONS, SOUND).
- Three title codes need all 16 buttons at once: every course, a 99,999,999 GB purse, every partner.

## Unused data

Every archive entry that holds data has a loader; 57 of the 227 are empty. Never loaded in play: a finished mirrored
Highway Star Road, and its ghost and bonus-game entries, which copy the normal Highway's. ![Mirrored Highway Star Road: the normal and the mirrored course at the same frame](img/bfr/mirrored_highway.png)
- Japan lists a `BREAK.BIN` at a development kit's load address; it is on neither disc.

## US and Japan

- The US adds the Atlus logo movie and a licence line on the title, and VIBRATION and SIGNAL in the pause menu.
  ![The US adds the Atlus logo movie and a licence line on the title, and VIBRATION and SIGNAL in the pause menu](img/bfr/pause_menus.png)
- The US shop's header reads SELECT COURSE; Japan's アイテムショップ (item shop).
- The ending movie differs (the credits); the other streams are the same.
- The US re-recorded four of the archive's replay records: the default ghosts for mirrored Star Express and mirrored
  Bomber Castle are named TEST, and player 1 of the VS attract demo USA. The names were not seen on screen.
- 50 save files work only on Japan (above).

## Cheats

| Effect | US | Japan |
|---|---|---|
| Money 99999 GB | `8014873C 869F` + `8014873E 0001` | `80143774 869F` + `80143776 0001` |
| Highway Star Road | `30148731 0081` | `30143769 0083` |
| All courses won | `30148733 00FF` | `3014376B 00FF` |
| Bomber Castle | `30148735 0004` | |
| All partners | `80148736 0FFF` | `8014376E 0FFF` |
| Slow motion with R1 | `8014896C 0020` | `80159772 0020` |
| Every track handles like snow | `8014896C 0004` | |
| All mirrored courses won | `30148734 003F` | |
| Item picker | `8008FE34 3F8F` + `8008FE36 0802` | `800925EC 497D` + `800925EE 0802` |
| Free camera (while paused) | `801487F8 0009` | `80144734 0009` |

Written in BizHawk on both versions. Japan's Bomber Castle flag alone does not add the course, so it has no code here.
None was run on a GameShark. ![Money 99999 GB: the shop on the US and Japan versions](img/bfr/money.png)

## ★ Unused text, translated

Bytes 0-4 of each replay record in `DRACE.BIN` (entries 100-123: the default ghosts and attract demos) are a
five-character name, in the codes of the Japanese name fonts (しろボン at entry 103 confirms the table). The code that
copies a record header copies bytes 5-8 on, never the name; other readers were not searched.

| Address | Text | Translation | Why it's unused |
|---|---|---|---|
| ★ New entry 103 | しろボン | Shirobon, White Bomber's nickname | the name is never copied to the screen |
| ★ New entries 104, 107, 117 (and 114 in Japan) | [?]ハジメ[?] | Hajime, a given name, between two symbols whose codes are not decoded | same |
| ★ New entries 100, 101, 110, 111, 113 | TONO | a name or nickname, in romaji | same |
| ★ New entry 122 (Japan only) | WAKA | a name, in romaji | same |
| ★ New entries 102, 105, 106, 112, 115 | るるる | "ru-ru-ru", a hummed placeholder | same |

## Open

- Eggs, the Bank, the Breeder Room, Time Trial and VS mode were not played.
- The price table says 100 GB for the first course's ticket; the screen read in an earlier run said 1000.
