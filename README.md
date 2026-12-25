# ZipStock

A Rockbox theme for the SanDisk Sansa Clip Zip that looks like the player's original firmware. It also adds database menus for audiobooks, listing them by author, by series, or as all books. These menus use the tags your books already have, so you don't need to retag anything.

![ZipStock in the Rockbox simulator](screenshots/zipstock-simulator.png)
![Audiobooks by author and series](screenshots/zipstock-series.png)

The screenshots are screen dumps from the Rockbox simulator for the Clip Zip.

## Features

- **Main menu**: one large picture per page with a lower-case name, the way the original firmware shows it. Up and Down move between pages, and Select opens one. The pages are playing, library, resume, folders, radio and settings.
- **Lists**: five rows in a rounded font, with a blue selection bar. Long lines start scrolling sooner than Rockbox's default and glide a pixel at a time instead of jumping.
- **Now Playing**: the cover, author, book, series (or chapter or part number), chapter title, a progress bar, and time gone and left. The volume shows while you change it.
- **Audiobooks**: the library opens on Authors, Series and All Books, followed by the usual music menus with the books left out. (Under More, Recently Added, Most Played, Recently Played and Search still include books.)
- **Resume**: each book picks up where you left it, however you open it. When a book ends and the next one in the list starts by itself, that one resumes too if it is in an `AUDIOBOOKS` folder at the top of the player or the card.
- **Back button**: a short press goes back one screen, and holding it goes to the main menu, as on the original firmware.

## Requirements

- A Sansa Clip Zip already running Rockbox. The theme is made for the Clip Zip's 96x96 colour screen only.
- A computer to copy files to the player: Windows, macOS or Linux.

It was tested in the simulator against Rockbox development source of 2026-10-25, 2026-12-23 and 2026-12-24, and against the recommended build, `cdc6f4ce43` of 2026-12-16 (see [The build to use](#the-build-to-use)). Two of its files depend on the build; see [Which Rockbox build](#which-rockbox-build).

## Install

1. **Get the files.** Download `zipstock-theme-<version>.zip` from [Releases](../../releases) and unzip it.
2. **Copy the theme.** Connect the player. If you made your own `/.rockbox/tagnavi_user.config` or `/.rockbox/keyremap.kmf`, move them somewhere else first (on a Mac, press Cmd+Shift+. in Finder to see the hidden `.rockbox` folder): the theme's files take their place. Then copy the `.rockbox` folder from the zip onto the player's internal drive, not the microSD card, merging it with the `.rockbox` folder that is already there. None of Rockbox's own files are replaced. How to copy depends on your computer:
   - **Windows:** drag the `.rockbox` folder onto the player's drive. When Windows asks about files with the same name, choose to replace them.
   - **Linux:** most file managers hide folders whose names start with a dot; press Ctrl+H to show them. Drag the folder across and choose Merge (Write Into in KDE's Dolphin), then replace files with the same name.
   - **Mac: don't drag it in Finder.** Finder's Replace deletes the player's whole `.rockbox` folder: Rockbox itself, your settings, database and bookmarks. The player then stops at its boot screen until Rockbox is copied back over USB. Copy in Terminal instead, with this one command. `ditto` merges the folders and always replaces files of the same name. Use your unzipped folder and your player's name as it shows in Finder:
     ```sh
     ditto --norsrc ~/Downloads/zipstock-theme-<version>/.rockbox "/Volumes/<player>/.rockbox"
     ```
     That is the whole copy: don't drag anything afterwards. (Finder can merge if you hold Option while dragging, but it keeps whichever copy of a file is newer, and offers Merge only when the folders' top-level contents differ, so `ditto` is the safe way.)
3. **Save your settings.** Eject the player. So that you can go back to your own settings later, go to Settings > Manage Settings > Save .cfg File and give the file a name. Do this before picking the theme, because the file also saves which theme is in use.
4. **Pick the theme.** Go to Settings > Theme Settings > Browse Theme Files > `zipstock`.
5. **Load the settings.** Go to Settings > Manage Settings > Browse .cfg Files > `zipstock-setup`. This sets the main menu order, starts the player on the screen it was last on, makes Folders show only folders, music and playlists, and turns on autoresume, automatic bookmarks, play statistics (for Most Played and Recently Played), database updates at start-up, cue sheets on builds that still have that setting, and smoother scrolling. The main menu pictures come from Rockbox's icons, so leave Settings > Theme Settings > Show Icons on.
6. **Build the database.** Go to Settings > General Settings > Database > Initialize Now. It scans in the background, so give it a few minutes for a large library. Then turn the player off and on again.
   - Don't start playback until you've restarted. The scan holds the memory Rockbox needs to load a playlist, so opening Now Playing during the scan shows `playlist_resume(): OOM`. This is harmless: the scan carries on.
   - At start-up Rockbox asks whether to finish the database. Press Select, or wait 5 seconds. Any other button says no.
   - After that, the database updates itself at start-up whenever files change.
7. **Browse.** Go to the main menu, then library, then Audiobooks.

## Audiobooks

| Menu | What it lists |
| --- | --- |
| **Authors** | Each author, then their books. A book in a series starts with its series and number, so a series lists in order, for example "Harry Potter #5: Harry Potter and the Order of the Phoenix". |
| **Series** | Each series and number, then the book. Two editions of the same book both appear. |
| **All Books** | Every book, by name. |

The Audiobooks lists leave out Rockbox's [All tracks] and [Random] rows. On Rockbox 4.0 and builds dated before 261122, which can't leave them out, the older-build copy of the menus shows them.

### How books are found

- A file counts as an audiobook when it is inside a folder named `AUDIOBOOKS`, on the player or the card, or when its name ends in `.m4b`. The music menus leave these files out.
- Books are listed by their album tag, which holds the book title in most audiobook files. A book with no album tag is listed by its file name.
- A book split into several files gets one line per file, for example "Book" and "Book, part 2". Picking a book queues the rest of the list, so the next one starts when it ends.
- Series come from the grouping tag, written as `Series #N`.
  - A book in several series, tagged for example `Harry Potter #5; Wizarding World #5`, shows that whole tag as one row in Series, sorted by its first series. Rockbox doesn't split a tag, so the book doesn't also appear under Wizarding World.
  - This is the format [Audiobookshelf](https://www.audiobookshelf.org/)'s Embed Metadata tool writes. Any tag editor can set it too.
  - Only groupings that contain a `#` count as series, because Rockbox fills an empty grouping with the track title.
  - Books without a series still appear under their author and in All Books.

### Covers

Rockbox shows covers embedded in the file as JPEG, or a `cover.jpg` or `folder.jpg` file next to the book. It can't show PNG covers, so those books get a plain book picture instead. Progressive JPEG covers show in builds dated 261207 or later (a build dated 261206 may or may not), but not in older builds or Rockbox 4.0.

### Chapters

Rockbox handles chapters through its cue sheet support. Builds dated 261210 or later always have it on (a build dated 261209 may or may not); in older builds, `zipstock-setup` turns it on. Next and Previous then skip between chapters, and holding Select on Now Playing offers Browse Cuesheet, a list of them. For a book with no series, the line under its title shows the chapter, such as "3 of 12" (or the part number, for a book split into several files without chapters).

- **Builds dated 261104 or later** read the chapters stored inside `.m4b` and `.mp3` files, which most `.m4b` audiobooks have. A build dated 261103 may or may not do so. Up to 99 chapters show; in a book with more, the 99th chapter lasts to the end of the book. (With a cue sheet of 99 or more tracks, builds dated before 261129, and possibly 261129, jump to track 99 too early.)
- **Older builds and Rockbox 4.0** read only a cue sheet with the same name beside the book (`Book.cue` beside `Book.m4b`).

When a file has chapters inside it, Rockbox uses those and ignores a cue sheet beside it.

## The back button

`.rockbox/keyremap.kmf` changes only the back button, and only in lists and menus:

- A short press goes back one screen.
- Holding it goes to the main menu.

Left still goes back as well. In lists, holding the back button would otherwise open Rockbox's Quick Screen; there it goes to the main menu instead, and the Quick Screen is still on a long press of the back button on the playing screen. Everything else keeps Rockbox's own key layout.

Rockbox checks this file against its own build at start-up. If they don't match, Rockbox shows "key remap failed" and ignores the file. The theme works without it; the back button then behaves as Rockbox's default. See the next section for the copy that suits older builds.

## Which Rockbox build

Two files in the theme depend on how new your Rockbox is:

| Your Rockbox | `.rockbox/keyremap.kmf` | `.rockbox/tagnavi_user.config` |
| --- | --- | --- |
| Development build dated 261122 or later | the one in `.rockbox/` | the one in `.rockbox/` |
| Development build dated 261028 to 261121 | the one in `.rockbox/` | the one in `FOR-OLDER-ROCKBOX/` |
| Rockbox 4.0, or a development build dated before 261028 | the one in `FOR-OLDER-ROCKBOX/` | the one in `FOR-OLDER-ROCKBOX/` |

To use an older-build copy, copy it from the zip's `FOR-OLDER-ROCKBOX` folder into `/.rockbox/` on the player, replacing the file of the same name.

The build's date is at the end of the Version line in `/.rockbox/rockbox-info.txt`, as YYMMDD in UTC: `Version: 3911cef8da-261223` is a build of 2026-12-23. These dates hold for the builds rockbox.org publishes, which are made as each change lands; a build you compiled yourself from older source carries the day you compiled it. A build dated 261028 may come from either side of the key renumbering: if it says "key remap failed" at start-up, use the other `keyremap.kmf`. Likewise a build dated 261121 may or may not have `%hide_special`: if Authors and Series are missing from library > Audiobooks, use the older-build `tagnavi_user.config`.

Why they differ:

- **keyremap.kmf**: on 2026-10-28 Rockbox renumbered the Clip Zip (target 68 became 76), and the file has to carry the number of the build it is for.
- **tagnavi_user.config**: the Audiobooks lists use `%hide_special`, added on 2026-11-20 (US time, early 2026-11-21 UTC; builds dated 261122 or later all have it) to drop [All tracks] and [Random]. Older builds don't know it and leave out every menu line that uses it, so Authors and Series would be missing.

### Known problems in some builds

- **Freezes after a USB session.** Development builds dated before 261105 can freeze for good after the player has been connected to a computer, until a hard reset. Rockbox fixed two causes on 2026-11-04: a playlist lock left held when the playlist file couldn't be opened after USB (commit `9b1f1e9e`), and a database lock left held during a rebuild (commit `11c4f686`).
- **Database stuck "not ready", from Rockbox change `06df23e8`.** That change (2026-12-16, 18:24 UTC) marks the database as busy when a commit starts, and nothing marks it ready again if the commit has to wait for memory. In builds that also have `2c916242` (dated 261218 or later, and the last few dated 261217), Initialize Now and Update Now stay on "Building database" until the player is turned off. Every build dated 261217 or later has the change, and so do the last few dated 261216. The commit before it keeps the old database usable while an update waits, as Rockbox always did.
  - With Auto Update on (`zipstock-setup` turns it on), builds that have `06df23e8` but not `5f8a7d10` say "Please reboot to enable" in the library at every start-up, whether or not files changed: those dated 261217 to 261223, the last few dated 261216, and the first two dated 261224, among them the daily listed for 2026-12-24. In builds with Rockbox change `5f8a7d10` (2026-12-24, 04:29 UTC: the daily listed for 2026-12-25 and later, and builds dated 261224 made after that time), a start-up where no files changed is fine; after you add or change books, the library says "Please reboot to enable" once, and works again after one more restart. Initialize Now still never finishes. Update Now finished when tried in the simulator, with and without new files.
  - This was found in the Clip Zip simulator, where a commit always waits. The simulator has no directory cache, whose memory a real player can lend to the commit, so a real player may hit it less often or not at all. It hasn't been tried on one.

### The build to use

Until Rockbox fixes the database problem, the newest safe development build you can still download is commit `cdc6f4ce43`, the daily build listed for **2026-12-16**. It has the USB freeze fixes and `%hide_special`, so the theme's files work as they are. In the simulator its database stays usable. It is on Rockbox's [Clip Zip daily builds](https://www.rockbox.org/dl.cgi?bin=sansaclipzip) page, which keeps only about the last two weeks, so it drops off around the start of January. **Download it and keep a copy now.** Once it has gone from that page, the only ways to get it are a copy someone kept or building Rockbox yourself from that commit, following Rockbox's own build instructions.

To install it, unzip that day's Rockbox package onto the player's internal drive, merging its `.rockbox` folder with the one there (on a Mac, with `ditto` as in step 2 of Install), then copy the theme's files again. Afterwards, `/.rockbox/rockbox-info.txt` should start its Version line with `cdc6f4ce43`.

## Undo

- **Theme**: go to Settings > Theme Settings > Browse Theme Files and pick `cabbiev2`, Rockbox's default.
- **Audiobook menus**: delete `/.rockbox/tagnavi_user.config`.
- **Back button**: delete `/.rockbox/keyremap.kmf` and restart the player.
- **Settings**: deleting files doesn't undo what `zipstock-setup` changed. Load the settings you saved in step 3 (Settings > Manage Settings > Browse .cfg Files), which also puts back the theme you had, or choose Reset Settings there to go back to Rockbox's defaults, which also resets the theme to `cabbiev2`.
- **Your own files**: if you moved aside your own `tagnavi_user.config` or `keyremap.kmf`, copy them back.

## Development

### Layout

| Path | What it is |
| --- | --- |
| `theme/.rockbox/` | The theme, exactly as it is copied to the player. |
| `INSTALL.txt` | The plain-text install notes that ship inside the zip as `ZIPSTOCK-README.txt`. |
| `tools/ttf2fnt.py` | Converts a TTF font to Rockbox's anti-aliased `.fnt` format. |
| `tools/images.py` | Draws the bitmaps. Hand-made BMPs were the alternative, but they can't be reviewed in a diff, and the icons are drawn from shapes at several sizes, so changing a colour or size would mean redrawing each by hand. CI checks the committed bitmaps byte for byte against the script. |
| `tools/keyremap.py` | Writes `keyremap.kmf`. Rockbox's own Key Remap plugin makes the same file on the player, but it can't be scripted or checked. |
| `tools/Nunito.sha256` | The checksum of the font file the `.fnt` fonts are made from. |
| `AGENTS.md` | Notes for automated contributors. |
| `tools/sim.sh` | Drives a Rockbox simulator under Xvfb, for screenshots. |
| `LICENSE`, `LICENSES/` | The MIT licence, and the GPL text for the lines taken from Rockbox. |
| `build.sh` | Builds `zipstock-theme.zip`, the same bytes from the same commit. |

### Rebuilding the assets

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r .github/ci-tools/ci.txt
python3 tools/images.py theme/.rockbox/wps/zipstock
curl -fLo 'Nunito[wght].ttf' 'https://raw.githubusercontent.com/google/fonts/ba5b6e57f9ba58c967fbe54dafb5eaa12fcc77c9/ofl/nunito/Nunito%5Bwght%5D.ttf'
sha256sum -c tools/Nunito.sha256   # on a Mac: shasum -a 256 -c tools/Nunito.sha256
python3 tools/ttf2fnt.py 'Nunito[wght].ttf' theme/.rockbox/fonts
python3 tools/keyremap.py theme/.rockbox/keyremap.kmf
./build.sh
```

To check the skins, build Rockbox's own `checkwps` for the Clip Zip from a Rockbox source tree (its `configure` wants `sdl2-config`, from the SDL2 development package, though `checkwps` doesn't use SDL) and run it from `theme/`:

```sh
mkdir /tmp/cw && cd /tmp/cw && <rockbox>/tools/configure --target=sansaclipzip --type=C && make
cd <this repo>/theme && /tmp/cw/checkwps.sansaclipzip .rockbox/wps/zipstock.{sbs,wps,fms} .rockbox/themes/zipstock.cfg
python3 ../.github/ci-tools/skin-extra-checks.py .rockbox/wps/zipstock.{sbs,wps,fms}
```

`checkwps` exits 0 even when it prints a `WARNING` (an unknown setting in the `.cfg`) or a font `ERROR` (such as `ERROR: Bad font`), so read its output; CI fails on either.

`Nunito[wght].ttf` is the variable font from [Google Fonts](https://fonts.google.com/specimen/Nunito), fetched from the google/fonts commit above. The action numbers and target number in `tools/keyremap.py` must match the Rockbox build the file is meant for. They are documented in the script; `--rockbox-4.0` writes the older-build copy. `build.sh` writes both older-build copies into the zip's `FOR-OLDER-ROCKBOX` folder.

### Why the fonts have their own converter

Rockbox ships a converter, `tools/convttf.c`, and `tools/ttf2fnt.py` writes the same anti-aliased `.fnt` format. `convttf` can match the fonts' line heights and ascents (16/12, 11/9 and 17/14 px) with its options, for example `-X 72 -p 12 -Ta 1 -Td 1` for the list font. What it can't match:

- **Letter widths.** `convttf` sets each letter's width from its drawn bitmap. `ttf2fnt.py` uses the letter's advance, rounded down unless nearly whole, because Rockbox has no kerning and rounding up leaves gaps after wide letters such as m. On the 16-px font, 29 of the 94 printable ASCII characters come out a different width with `convttf`, most of them wider (e, c, r, v, x and y by 1 px, t and T by 2). That moves where lines are cut off and where scrolling starts: "Children of Time" grows from 89 to 95 px, so it no longer fits the playing screen's 90-pixel chapter-title line or, after its leading space, a 92-pixel list row.
- **Weights.** `convttf` has no option for a variable font's weight. It would need Nunito's static Bold and ExtraBold, or an undocumented trick (a named instance passed as `-t <n×65536>` with `-o`).

Switching would change how every line of text looks, so the theme keeps `ttf2fnt.py`.

Its output depends on the Pillow version and its text-layout library, so CI pins both: it rebuilds the fonts with the Pillow in `ci.txt`, from the `Nunito[wght].ttf` of a fixed [google/fonts](https://github.com/google/fonts) commit checked against `tools/Nunito.sha256`, and fails unless they match the committed `.fnt` files byte for byte. The control codes U+007F to U+009F are left out, because Nunito has no glyphs for them and Pillow's layout library fails on them; like any code outside the script's list, they draw `?`.

### Notes on Rockbox's database menus

These behaviours were found while testing `tagnavi_user.config` in the simulator:

- In a `%format` condition, clauses are joined by spaces. An `&` silently ends the condition.
- An empty tag compares as `<Untagged>`. Rockbox's own `tagnavi.config` tests for `[Untagged]`, which never matches.
- A missing track number is stored as -1, and an empty grouping is stored as the track title.
- `[All tracks]` and `[Random]` are added to every list above the title level. Since 2026-11-21 UTC (`0e450f00`) a menu line can drop them by ending in `%hide_special`; older builds skip a line that does.
- A `%format` condition on a text tag only works if the list's own search has opened that tag, or if the database is loaded into RAM. Otherwise the condition silently fails. The book menus carry always-true clauses (`album !~ "~~~"`) to open the tags their formats test.

### CI and releases

CI runs on pull requests and on pushes to `main`. For two Rockbox sources, the recommended build and the newest one tested (both pinned by commit in `.github/workflows/ci.yml`), it builds Rockbox's own `checkwps` and checks:

- the skins and the theme file, loading their fonts and checking that each bitmap they name exists (the bitmaps' contents are checked below);
- every setting name in `zipstock-setup.cfg` (except `cuesheet support`, which newer builds dropped), the values of its on/off and choice settings, and the main menu items it names;
- the action, context, button and target numbers in `tools/keyremap.py`, against that source's headers;
- `tagnavi_user.config`, with `.github/ci-tools/tagnavi-checks.py`: every word outside quotes must be a keyword or operator in that source's `apps/tagtree.c`, and every format and menu the file names must be defined in it. It checks words, not grammar: a missing `?` before a condition gets past it. Rockbox has no checker for these files and silently skips a line it can't read.

For Rockbox 4.0 it checks the skins and that each bitmap they name exists (4.0's `checkwps` loads no fonts and doesn't read `.cfg` files), the older `keyremap.kmf`'s numbers, the older `tagnavi_user.config` in the same way, and that 4.0 still has the `cuesheet support` setting. What the menus list is only seen on the player or in the simulator.

It also checks:

- the few skin mistakes `checkwps` passes: a sub-image number past its bitmap's count, a bitmap whose height doesn't divide into its sub-images, and `%Vd` naming no viewport;
- the bitmaps, byte for byte, against what `tools/images.py` draws;
- the fonts, byte for byte, against what `tools/ttf2fnt.py` writes from the pinned font file;
- `keyremap.kmf`, byte for byte, against what `tools/keyremap.py` writes;
- that the zip holds every file the install notes name.

CI doesn't run the simulator. The screenshots are taken by hand with `tools/sim.sh`.

To release, push a tag, or run **Release** from the Actions tab and give it the tag name:

```sh
git tag v1.0.0 && git push origin v1.0.0
```

The release workflow runs the same checks and refuses a commit that isn't on `main`, as a guard against releasing the wrong commit by mistake. It is not access control: anyone with write access can publish or edit a release directly. A tag ruleset on `v*` narrows who can create release tags; if it restricts tag creation, check that **Run workflow** can still create its tag. Then the workflow publishes `zipstock-theme-<tag>.zip` with a `SHA256SUMS` file, and, while the repository is public, signed build provenance. A tag containing a hyphen, such as `v1.1.0-beta.1`, is published as a prerelease.

## Licence

ZipStock is under the [MIT License](LICENSE): the theme files, menus, bitmaps, screenshots and tools.

Some music lines in `tagnavi_user.config` come from Rockbox's own `tagnavi.config`, so those menus match Rockbox's: the formats `fmt_title` (adapted), `fmt_mostplayed` and `fmt_lastplayed`, and the Search, Recently Added, Most Played and Recently Played lines. They stay under Rockbox's licence, the GPL v2 or later: its text is in [`LICENSES/GPL-2.0-or-later.txt`](LICENSES/GPL-2.0-or-later.txt), copied from Rockbox's `docs/COPYING`, and in the zip as `ZIPSTOCK-GPL-2.0.txt`.

The fonts are [Nunito](https://github.com/googlefonts/nunito), © 2014 The Nunito Project Authors, under the SIL Open Font License 1.1 (`theme/.rockbox/fonts/Nunito-OFL.txt`).
