# Remapster

A map addon for Windower 4 and Ashita v4. It draws the maps of [`zones/`](../../zones/README.md) in the game from their SVG, with one DLL for both launchers. It is in beta. How to install and use it is in [`install/`](install/), one text for each launcher.

## Parts

| folder | what it is |
|---|---|
| `crates/core` | What to draw and what a click does. No unsafe code, no Windows, no files, no threads. `src/core/` is the addon as a whole: what comes in, one frame, what goes out. Every other file beside it is one subject. |
| `crates/raster` | Draws map tiles, icons and text from SVG with [resvg](https://github.com/linebender/resvg), reads the map pack and the themes, and reads and writes the settings and pins. No unsafe code. |
| `crates/game` | The DLL: Direct3D 8, the hooks, both launchers, the threads. The only part with unsafe code. |
| `crates/preview` | Paints what the core wants drawn to a PNG, without the game. `rm-preview` alone lists its options, such as `--full` for the full map. |
| `windower/` | The Windower addon that loads the DLL. |
| `data/` | All words, and which marker has which picture. |
| `routes/` | Hand-drawn routes and notes over a map, by Spalose: see "Routes" below. |
| `themes/` | [`GUIDE.md`](themes/GUIDE.md), which says how to make a theme, and our own themes `paper`, `midnight`, `blueprint`, `dark-clean` and `game`: of each the folder, and the zip that is made of it. |
| `tests/themes/` | Theme packages for tests only. `moonlight` and `lantern` are good examples too. |
| `install/` | What players read first: install, update, remove, what to send us. One text for each launcher. |
| `tests/BY-HAND.md` | What only people can test: real Windows, a real gamepad, a weak graphics card, the retail server. |
| [`tools/addon/`](../../tools/addon/) | Builds the map pack and the packages for players. |

Where to look in `crates/core/src`:

| file | subject |
|---|---|
| `core/` | `act.rs`: what somebody asks for. `apply.rs`: what new files and settings change. `widgets.rs`, `fullmap.rs`: one frame. `themes.rs`: choosing a theme. |
| `minimap.rs`, `parts.rs` | Where the parts of the minimap are, and which there are. |
| `full.rs`, `window.rs`, `frame.rs` | The full map: what it shows, its window, and how that is moved and resized. |
| `title.rs`, `list.rs` | The region, the zone and the map in its title, and the lists that open from them. |
| `labels/` | The names on the maps: made, given a picture, given a place, drawn. |
| `sheets.rs`, `names.rs`, `board.rs`, `paper.rs`, `tiles.rs` | The textures: `asked` of the tile thread, `coming` from it, `ready` in the game. |
| `open.rs` | Which of the settings window and the edit mode is open. |
| `settings.rs`, `settings/old.rs` | The settings, and what only files of 0.2.0 and the test versions after it need. |

## Build and install

`cargo test --locked --workspace` runs the tests. It needs only [Rust](https://rustup.rs), which fetches the version in `rust-toolchain.toml` by itself. A test about a font that is slow to draw measures time, and can fail on a computer that is busy with other work.

The DLL is a 32-bit one for Windows:

- **On Windows**, with the C++ build tools of Visual Studio: `rustup target add i686-pc-windows-msvc`, then `cargo build --release --locked --target i686-pc-windows-msvc -p rm-game`. It is in `target/i686-pc-windows-msvc/release/`.
- **On Linux**, with `rustup target add i686-pc-windows-msvc` and the scripts below, which also make the packages. `build.sh` says at its top what it needs. Microsoft's libraries come from [xwin](https://github.com/Jake-Shadle/xwin), which unpacks them for `x86` when told to, and `XWIN_DIR` is that folder.

```sh
tools/build.sh           # the DLL for both launchers, build/remapster.dll
tools/build.sh test      # the tests that need no Windows
tools/build.sh standin   # runs the DLL as both launchers in a small stand-in game, under Wine
tools/package.sh         # what players install: a zip for each launcher, in build/packages of the repository
```

Pull requests that change the addon, or what its tests read, run the tests and the lints of the DLL on Linux, once they are no draft. Those that change `zones/`, `tools/`, `assets/`, or `data/` or `themes/` of the addon, build the whole map pack and run the tests of `tools/addon`, also as a draft; when they change only the maps, markers or exits of zones, that is all they run. The tests of the core and of the files on Windows, and a build of the DLL there, run only by hand:

```sh
gh workflow run remapster.yml --ref BRANCH    # add -f job=linux for the tests on Linux, as for a draft
```

To update, replace the DLL, the Lua file, `data/` and `maps/`. Leave the players' folder alone.

Pictures of the whole look are compared with `crates/preview/tests/looks/`. After a change that is meant, look at the new ones and keep them with `KEEP=1 cargo test -p rm-preview --test looks`.

The maps come from [`tools/addon/`](../../tools/addon/README.md).

| | Windower 4 | Ashita v4 |
|---|---|---|
| the DLL | `addons/remapster/remapster.dll`, next to `windower/remapster.lua` | `plugins/remapster.dll` |
| `data/`, and the map pack as `maps/` | `addons/remapster/` | `resources/remapster/` |
| what players change | `addons/remapster/settings/`, their themes in `addons/remapster/themes/` | `config/remapster/`, their themes in `config/remapster/themes/` |
| load it | `//lua load remapster` | `/load remapster` |
| commands | `//rmap` lists nearly all of them | `/rmap` |

## Packages

After each change of the addon's code on `master` GitHub builds both zips and tests them, and keeps them at the page of the run for 14 days (`addon-packages.yml`). `tools/package.sh` does the same here: it takes the commit that is checked out, and stops when something is not committed. Neither publishes anything. GitHub links the DLL with Microsoft's linker, this script on Linux with LLVM's, so the two DLLs are not the same bytes. The version and the commit are in the name of the zip and in what `rmap version` says.

**The version** has four numbers, such as 0.7.0.1: major, feature, fix, maps. The first three are the code's and stand in `Cargo.toml` and in the Lua file, as Rust takes no more than three. The fourth is in [`zones/version.txt`](../../zones/version.txt) and counts the published sets of maps. The pack carries it in its index and the DLL reads it there, so a new pack with an old DLL shows the right one. `rmap version`, `error.log` and the zip have all four. The launchers' own lists have those of the code: Windower the three with the commit, Ashita 0.7, as it takes only a number there.

Who makes a release raises its numbers first, in the pull request with the notes ([docs/release.md](../../docs/release.md)). A number that was released never comes again with other contents, and the publish script stops when it would.

| number | raise it when |
|---|---|
| major | Akaden and Spalose say so, such as for the end of the beta. The other two of the code begin again at 0 |
| feature | players get something new, or a theme, a setting or a command works in another way. The fix begins again at 0 |
| fix | only mistakes were repaired |
| maps | any map, name, exit or marker is another one than in the last release. It only goes up by one, and never begins again |

- **Install and update are the same:** unpack over the launcher's folder. The zip has no file in the players' folder, and none in their folder `themes`, so what players made stays.
- **An update needs a restart of the game,** as the DLL stays loaded. On Windower the Lua file and the DLL compare their versions, commit included, and chat says so.
- **Nothing leaves that must not:** [`tools/addon/leaks.py`](../../tools/addon/leaks.py) looks into both zips, the DLL too, and there is no zip when it finds something. A new kind of file has to be added there.
- **Licences** come from the crates' own files, by [`tools/addon/licences.py`](../../tools/addon/licences.py). A crate without one that fits stops the build. Our own three lie beside them, in the folder `licences`.

## Licences

The code of the addon is under the [Apache License 2.0](../../LICENSE). Whoever passes it on, changed or not, passes on [`NOTICE`](../../NOTICE) too, which names the project.

The maps, the routes over them, the markers, the paper, our five themes and the map data are under [the licence of the art](../../ART-LICENCE.md). **A changed version of the addon may not have them in it without permission of Akaden or Spalose.** Only a theme that somebody made from `midnight`, `blueprint`, `dark-clean` or `game` needs no permission there, if it names us and has no pieces of `paper` in it. The DLL has our five themes in it, the zips in `themes`, so a changed version needs other themes there too.

Authors of themes may put pieces of `paper` into a theme of their own, and may begin with a copy of `midnight`, `blueprint`, `dark-clean` or `game`, if the theme names us. The pictures of ships (`ship-*.svg` in `paper`) are made from the stencils and are under the licence of the code, as those are.

The fonts and the crates keep their own licences. Microsoft's libraries for the DLL, as xwin unpacks them, never belong in git: they come under Microsoft's terms, which you accept when you run xwin.

Remapster is not made or approved by Square Enix.

## Errors

After a panic, or an error that it cannot go on with, the map turns itself off. Chat has one line with the way to try again and the file to send: `error.log` in the players' folder. When the DLL cannot get into the game's drawing at all, chat says that a restart helps, and the error is in the file too. So are errors that cost only a few frames, and files of the map pack that are missing, damaged or of another version. Those look like a zone without a map, so chat says once that the zip has to be unpacked again.

Another addon can put back the game's drawing function that it found at its own start, and ours is out until the game restarts. The launcher's side then still runs and `Present` no longer comes: after five seconds chat says it once (`look_for_hook` in `game/src/addon.rs`). It does not put itself back.

Each entry has the time, the version, the launcher, the seconds since the start, the size of the picture, the number of the zone, the memory in use and the error, cut at its first quotation mark, as a name could follow. It never has names of characters or chat. It begins again at 64 KB (`game/src/report.rs`).

## Keys, commands and gamepad

| | |
|---|---|
| Alt+M | opens and closes the full map |
| Escape | ends the typing of a name and takes back what was typed; closes the right-click menu or a list of the title; without one, the window of a pin, the settings or the edit mode; without those, the full map, unless it is pinned |
| right click on the full map | opens a menu for what is under the mouse |
| the gamepad's back button, only on Ashita | the same as Escape, but not while you type a name |

The game does not get a key that did something here, nor any key while you type the name of a pin. While you type in chat, all keys are the game's, and so they are while the map cannot show: in a cutscene, between zones, under an open menu and after `hide`. A fallen player has such a menu open until the raise, and can use the key all the same. `open` in the settings is the key that opens the map.

**While a menu of the game is open**, a click, the wheel and the mouse itself belong to what the player sees on top. All windows of the game then lie over a pinned full map, the minimap, the settings and the edit mode, and the chat log and the list of the party are among them. What happens on one of them is the game's, and nothing of ours lights up there. What none of them covers works as always. Whoever got the press of a button keeps the mouse until the release, so a drag of the map goes on across a menu. Two things lie over the menus and take the clicks there: the minimap when it is set to `top`, and the window of a pin.

- **Where the windows are** is in the game's memory. `game/src/windows.rs` reads it on the drawing thread in each frame with a menu open, and `covered` in `core/src/input.rs` has the rule. Nothing is written or called, and a read that fails cannot stop the game.
- **When that is not known**, after an update of the game or when a value cannot be true, all of ours counts as covered. A pinned map and the minimap then take no clicks until the menu closes. Keys and commands still work. Chat says it once when the game is a version that the map does not know.

**The mouse cursor of the game lies over all of ours.** With "hardware mouse" on, Windows draws it above everything, and there is nothing to do. With it off the game draws it as the last part of its interface, before the end of the scene, which is when we draw the full map and whatever else lies over the interface. So `before_draw_up` in `game/src/hooks.rs` keeps that one call back, and the renderer sends it after ours, with the game's own picture and states. `game/src/cursor.rs` says how it is known. Nothing is drawn for a frame in which the game draws no cursor, as while the camera turns or with a gamepad, and nothing is kept back while only the minimap shows under the interface.

On Windower the addon binds these keys, as `//bind` does: Alt+M while the full map can open or close, Escape while it would close something of ours: a menu, the window of a pin, the settings, the edit mode or the map. If you have bound one of them yourself, your bind is replaced and is gone afterwards. Name another key as `open` in the settings to keep it.

| after `//rmap` or `/rmap` | |
|---|---|
| `full` | opens and closes the full map |
| `close` | closes the full map |
| `pin` | keeps the full map open, or lets it go again; menus lie over a pinned map and get the clicks on them. Somebody who opens the map while a menu of the game stays open gets it pinned, as another one would not show |
| `window` | the full map is a window of your own place and size, or maximized |
| `window reset` | puts that window back in the middle, at its first size |
| `center`, `back` | puts you in the middle of the full map, on your own map and at the same zoom, or shows the map that it showed before |
| `in`, `out` | zooms the map that you see |
| `rotate`, `rotate camera` | what is up on the minimap: `north`, `you` for where you face, or `camera` for where the camera looks. Alone it goes to the next one |
| `cone`, `cone you` | shows the view cone on both maps or not; `cone camera` and `cone you` say where it starts |
| `paper` | a picture lies over the maps, which is old paper in our theme, or they have a flat colour |
| `compass`, `minimap` | shows it or not |
| `hidecompass` | hides the game's own compass with its clock and position, or gives it back |
| `lock` | the minimap lets clicks through to the game, or keeps them |
| `top`, `under` | draws the minimap over the game's interface or under it |
| `layer monsters` | shows or hides one of `travel`, `shops`, `npcs`, `monsters`, `players`, `party` and `pins`: in the full map while it is open, else in the minimap. `route` is only on the full map |
| `watch Leaping Lizzy` | puts a ring around the dots with that name, in capitals or not, with quotes or without |
| `unwatch Leaping Lizzy`, `unwatch` | takes it away from that name, or from all of them |
| `show`, `hide` | turns the map on and off |
| `settings` | opens and closes the settings |
| `size 80`, `size` | makes everything of ours larger or smaller, from 50 to 150 percent, or says how large it is. A small screen does not go down to 50: one 1080 high stops at 70 |
| `edit` | begins the edit mode, or ends it: drag the minimap, the compass or a button, pull a corner to resize |
| `theme` | which themes there are |
| `theme moss`, `theme mine/moss` | uses this pack for each widget that it has a theme for; with the name of the package when several have a pack `moss` |
| `theme minimap moss`, also `fullmap` or `compass` | the same for one widget |
| `theme zip mine` | makes a zip of the package `mine` that lies in the folder `themes`, if nothing in it is wrong, and says what is hard to see |
| `share` | makes your changes the start for all characters, except whom you watch |
| `reset`, `reset all` | undoes your changes; with `all` also those for all characters. The old file is kept beside the new one. Pins are never touched |
| `version` | the version and commit of the map, and the launcher |
| `stats` | the time that the map takes on the game's drawing thread, how much of it reading the characters takes, how often it moved the game's compass, and the memory and handles that the whole game uses. Counting the memory takes a few milliseconds |
| `pad 9` | only on Ashita, see below |
| `who`, `who 11`, `who doors` | for developers, see the end of this file |

An XInput gamepad needs no setup. Any other one sends its buttons as numbers, and the map takes button 9 for the back button. If yours has another number, say it: `/rmap pad 7`. Put that line into the script that Ashita runs at its start, after the one that loads the map, to keep it. Windower does not tell addons about gamepads, so there the full map opens and closes by key, mouse and command only.

`/rmap` without anything behind it is also a command of the game, for its region map. On Ashita our plugin gets it first. On Windower the game keeps its own, as ours begins with two slashes.

The map is away during an event: a talk, a question of the game, a cutscene. The launchers do not know all of them, so the DLL reads the flag that the game itself uses (`in_event` in `game/src/client.rs`). A shop is no event for the game, so the map stays (seen in the game; no test covers it).

The DLL stays loaded until the game closes, also after an unload. To try a new build, close the game, copy the files and start it again. Never write over the DLL while the game runs. Windows does not allow that, but Wine does, and then the loaded DLL loses its addresses and the game crashes, also after an unload.

## Dots and markers

| | |
|---|---|
| on the map | Everybody whom the game shows near you and who is on your own map. When the full map shows another floor, it has no dots. A small arrow beside a dot: more than 6 yalms above or below you. The mouse over a dot says the name. |
| your own pet | A light triangle, just below your arrow, so a pet at your feet does not hide where you are. |
| on the minimap's rim | Party members, your target and the one that you track, when they are farther away. Nobody else. |
| gone | Whoever is on another floor, or may be: a floor counts when the game has said it twice in a row. And whoever is not in the newest list. All of them, when no list came for a second. |
| a watched name, or the one that `tracking_continuity` hands over | A ring around a dot that shows without it. No sound, no message, no mark on the rim, no dot of its own. |

The game's own memory says who is there, in the same way for both launchers. A character gets a dot only when the game shows it: `is_shown` in `game/src/people.rs` has each condition with its reason, and in doubt somebody is left out. If a new version of the game keeps its characters elsewhere, chat says so once and there are no dots.

The letters and numbers of the map's cells stay at the edges of the full map while it moves. They come from the same code as the position (`Cell` in `core/src/state.rs`), and `core/src/ruler.rs` places them. They look as those on the finished maps ([SPEC 44](../../docs/mapgen/SPEC.md)). The minimap has none. Your own cell is marked, and so is the one under the mouse.

**Which map somebody is on** is the game's own number, for you and for everybody else. On some floors it is not right. On the ferries and airships the game says 0 on every deck, and at one step a map that the ship does not have. For such floors the pack has a list of boxes, `decks`, and `Index::map_at` in `core/src/pack.rs` has the rule:

1. The first box that holds the place says the map, whatever the game says.
2. In no box the number counts when the zone has a map with it.
3. Else it is map 0. In a zone without a map 0 it is what the game says, and its 0 there keeps the map that is shown, as in a jump.

A box belongs only where the game's number is wrong or missing, or where it cuts a piece out of another box. Every other place goes by the number. A box must not reach into a floor whose number is right, as it would win there. The decks of a ship have names instead of numbers, and the title of the full map shows those. A list that makes no sense counts as none.

**The title of the full map** has the region, the zone and the map, and each opens a list. The regions with their zones come from [`zones/world.json`](../../zones/world.json), in `regions` of the pack's index. An older pack has none, and then the title has no list for the region and the zone. A map is called by its name or by the number in the title of the finished map, `number` in the index, which is another one than the game's. The list of maps is there only for a zone with several. Names that are too long for the window get shorter, that of the region first. A list is made when it opens and only its rows that show are drawn, so a closed one costs nothing. `core/tests/lists.rs` holds the rules.

**The full map is maximized or a window.** It starts maximized. The button beside the pin makes it a window, and the same button maximizes it again. So does "Maximize" on the page "Full map" of the settings, which can also put the window back to where it was at the start. `core/src/frame.rs` holds the rules, and the last tests in `core/tests/full.rs` play them with the mouse.

- **Move it** by the title, where no button or name is. Three lines mark a part of it that is always free. Within 10 pixels, on a screen 1080 high, it jumps to an edge or the middle of the screen, as the minimap does in the edit mode.
- **Resize it** at an edge or a corner. What the mouse can take hold of lights up. The map keeps its zoom, and the window shows more or less of it.
- **A maximized map does not move.** Its title and its edges do nothing, so nobody moves it by accident. The button comes first.
- **It never leaves the screen.** It is never larger than the maximized map, so no size needs more tiles. The least size follows from the theme: the shortest title, the buttons and a map 420 pixels wide have room, which is about 430 by 410 pixels on a screen 1080 high with the interface at 75 percent, and 580 by 550 at 100. Another size of the interface leaves the place and the size of the window as they are, unless its controls need more room. In a narrow window the region leaves the title first.
- **Its place** is kept as the distance from the nearest corner, or from the middle of the upper or lower edge when it is exactly in the middle, on a screen 1080 high, below `[fullmap]` in the settings: `corner`, `offset`, `width`, `height` and `maximized`. On a smaller screen it is moved and made smaller until it fits, and the settings keep what the player chose.
- **While it is resized** no picture is made and nothing is written. When the mouse lets go, the settings are written, and the names once more if the title has another length now.
- **The minimap and the compass** are away while the full map is open, however small it is.

The switches at the left of the full map belong to the full map; `layer` has those of both, and so do the pages "Full map" and "Minimap" of the settings. `[layers]` in the settings says what shows at the start: without it all but other players and the route. `core/tests/dots.rs` holds the rules of the table.

**The pictures of markers** are those of the old addon, one PNG for each kind: `raster/src/marker.rs`. At an interface size of 100 percent they are drawn pixel for pixel. The shop signs (76 to 78 pixels) then have half their size below 1620 lines and their own above, all others always their own. At another size each is that much larger or smaller. The half is made once, with the sheet. `data/markers.toml` says which kind has which picture and which pixel of it stands on the place, and the pack takes that over as a share of the picture's size. A marker whose picture is missing or damaged has that of an exit, and chat says so once. A theme can make all of them larger or smaller, put a plate under them (`[markers]`), and have other pictures in some zones, in folders such as `icons-dynamis`. Only a theme that has such a folder is drawn again when the zone changes.

**The mouse over a marker** says what it is, and over an exit without a name where it leads. The same goes for a number at one of many ways into a zone, whose name is only in a box on the map ([SPEC 57](../../docs/mapgen/SPEC.md)). The name of an exit says it itself.

## Routes

Two maps have something that Spalose drew by hand for the first addon: Attohwa Chasm its route, and map #4 of Castle Oztroja (151/4) no route but notes, with the passwords of the brass statue. The layer `route` shows both, off at the start: a switch at the left of the full map, below the pins, an entry in the right-click menu, and `rmap layer route` while the full map is open. Only a map that has one has the switch. The minimap never shows it, also when settings from version 0.2.0 have it on there. Abyssea - Attohwa has no route, as its slopes are others.

It is a picture, `routes/<zone>-<map>.png` of 2048 by 2048 pixels, or a drawing, `routes/<zone>-<map>.svg`, over the whole map. With both, the drawing counts. `tools/addon/pack.py` puts it into the pack and says `route` of the map in the index. `raster/src/route.rs` lays it over the finished tiles, as the paper is, so it lies under names, markers and dots. A drawing is as sharp as the map at every zoom. It is square, has plain shapes without blur and without a picture inside, and at most 4 MB. Of a picture, at the closest zoom, 32 pixels for a unit of the map, each pixel is 8 wide on a screen 1080 high. That of Attohwa Chasm is painted with a soft brush, so it only gets softer, and the frayed edges show a little of the pixels. The notes of Castle Oztroja are lifted off the hand-drawn map, with the light glow that lay around the writing there. On a dark theme that glow is a grey cloud behind the words. A route has its own colours in every theme.

## What moves

The drawbridge of Port Bastok is on the maps as it stands in the game: when it goes up, its halves open and the water shows between them. The finished map has it down, and nothing is drawn over it then, nor while nobody knows how it stands. It has no switch, as it is a part of the map.

**What is where** comes with the pack, `moving` in the data of a map, from [`zones/<zone>/moving.json`](../../docs/zone-data.md#moving-things), which says what moves and how, and `moving.generated.json` beside it, which says where. A list that makes no sense counts as empty.

**How a door stands** is in the game's own table, as the characters are. `game/src/movers.rs` looks for the doors in it five times a second and at their state in every frame: 8 is a free way and 9 a closed one. It counts only while the game knows it, which is when the door is in the world and not out of date. The core puts the two together by the door's four letters, and keeps the last state for one second.

**Ships** are on the maps of ten ports where the game draws them, from the moment they come in sight until they are gone. A ship is a picture of the theme, as large as the real one, and turned with it. It is as sharp as the walls: `core/src/moving_art.rs` asks for it anew when the tiles have another level, on a sheet of its own of at most 2 MB on a screen 1080 high, 8 MB at the two closest steps of the zoom, once a ship is in view. The one from before shows until then. It lies under names, markers and dots. On the full map it ends with the sheet. `game/src/crowd.rs` takes the place and the direction from the object that the game draws. They count only if that begins like a ship, which `client::ship` finds out once at the start. After an update of the game that moves them there are no ships, and chat says so.

**Lifts** are on the maps where their platform is. It is solid when it is within 2 yalms of your height, and from 5 yalms on only its trace is left. On another map of the zone than yours, the height of the ground there counts, `floors` in the pack. While the platform moves it has an arrow, up or down. Both are pictures of the theme, as sharp as the walls in the way of a ship. The height comes from the object that the game draws, which has to be of the class of lifts (`client::lift`). Without that class there are no lifts, and chat says so. The place comes from the pack, as the game's table can have the wrong one.

**Gates** close their way on the maps while they do so in the game, such as the boulder of Kuftal Tunnel and the Brass Doors of Castle Oztroja. `zones/<zone>/moving.json` says which. A closed one is a bar from wall to wall, at least 3 pixels thick. Below 6 pixels, as at the usual zoom of the minimap, it is a plain line in the colour of the walls. While the way is free it draws back to one end until a fifth is left, in as many seconds as the pack says. The game knows a gate only near you, on our test server within 50 yalms. Farther away its place has a mark in dashes instead, which says that there is a gate and that nobody knows how it stands. A map of another zone than yours has neither. Both are pictures of the theme, as sharp as the walls.

**The rooms of Nyzul Isle.** Each floor there is a part of a map, and its doors stand in another way each time. So the map of zone 77 that you are on shows only what you can get to, as far as anybody knows (`core/src/rooms.rs`). An area is the floor between doors, `areas` of a map in the pack's index.

- **In full:** an area that you were in, or in which an enemy was seen, as enemies stand only where players get. Also what open doors join to it. An enemy counts behind a closed door too, and when nobody knows the way to it yet. One that dies has shown it already, but one that was dead before you came near does not count. NPCs, chests, lamps, pets, trusts and players do not, as some of them stand in rooms that nobody can enter.
- **Faint:** an area behind a door that the game has not told about yet. The tile shows with 30 % of its strength on the paper.
- **Hidden:** the rest. The paper and its grid show there.

A closed door has its bar. One that nobody knows has a mark in dashes, at least 26 by 9 pixels on a screen 1080 high, `gate-unknown-rooms` of the theme. A door between two areas that do not show in full has nothing.

What has shown stays until the next floor, and so does a door that was open once. The next floor begins when you are more than 20 yalms away from one frame to the next, or when an open door closes. The game closes the open doors about 3 seconds before it takes you to the next floor, and at no other time in the runs that we recorded.

For 2 to 3 seconds after the jump the game still lists doors and enemies of the floor before. So what it listed last before the jump counts as old, and so does what it lists in the first 1.5 seconds after. An old thing counts again once it was gone from the list. It also does when its door stands in another way, when the enemy of that number is more than 15 yalms from there, or when 8 seconds are over. In an event the addon reads no list, so nothing counts as gone. An enemy in a doorway, or at a wall between two areas, counts for neither.

One case stays open. If the next floor starts within 20 yalms of where you stand, and no open door was near enough to be seen closing, the map keeps what it showed. That did not happen in our records.

The whole map shows when a door within 20 yalms has no state for 6 seconds, until the next floor, and while you stand for a second where the map has no room. Every other map is whole. The switch is "Nyzul Isle: only open rooms" on the page "General", `rooms` below `[maps]`, and it is on at the start. With up to 309 pieces a map, the core needs at most 0.04 ms more in a frame on the PC where we measured. `cargo test --release -p rm-core --test rooms -- --ignored --nocapture` measures it.

**Gas** that comes and goes is in Attohwa Chasm and Abyssea - Attohwa, at 22 places each. In the game each is a door without a leaf: closed means that the gas is there, open that the way is free. So the addon reads it as it reads a gate. While the gas is there the map has a see-through cloud, as wide as the door, in the colour of the bars that close a way. While the way is free there is nothing. Where the game does not know the door, which is far from you, there is the outline of a cloud in dashes. A cloud is at least 18 pixels wide. Below 40 pixels it has fewer and bolder lines. The dark clouds on these two maps are part of the drawing: gas that never goes away.

**The bridge** (`core/src/moving.rs`) moves by the clock, as its door only tells the state: it waits 0.45 seconds and then turns evenly up to 45 degrees in 5.1, as measured in the game. The picture is the map's own. Each half is drawn back towards its end, as far as it gets shorter from above, and what shows between them is the ground from one grid cell further west. So it fits every theme.

## Turning and the view cone

**What is up on the minimap** is the player's choice: north, where the character faces, or where the camera looks. It is north at the start. It is on the page "Minimap" of the settings, in the menu of the minimap's button "Layers" (our theme has that button off, and the settings turn it on), in the right-click menu and in `//rmap rotate`. The arrow always shows where the character looks, so with the camera it can point to any side. The full map always has north up. The settings file has it as `turns` below `[minimap]`: `"north"`, `"you"` or `"camera"`. The `true` and `false` of earlier versions still count, as `"you"` and `"north"`.

**The view cone** shows on both maps what the game's picture has in it (`core/src/cone.rs`). It lies on the map and under everything else, and walls do not end it.

| | |
|---|---|
| how wide | As wide as the game's picture at that moment, from the projection that the game gives Direct3D. So it follows the shape of the screen, the game's own zoom and addons that change the view. |
| where it starts | At the camera, some yalms behind the player, as only then its sides are those of the picture. Or at the player, which looks simpler and is off by those yalms. |
| when the camera looks down | It gets wider. Seen from above, what is in the middle of the picture gets closer to the camera, and what is at its sides does not. Its sides are right for the middle row of the picture. |
| how long | 100 yalms, fading all the way. The game shows nobody farther away than 50. |
| when it is away | While the camera is not known, or looks straight down. On the full map also when it shows another floor than yours. |

Switch and start belong to the player, on the page "General" of the settings: `cone` and `cone-from` below `[maps]`. Its colours are `cone` and `cone-edge` in `map.toml`, with stronger ones for Dynamis. Its strength, length and edges are `[cone]` in the theme of each of the two maps.

**The camera** is the view and the projection that the game gives Direct3D to draw the world with (`Device::camera` in `game/src/d3d8.rs`, `game/src/view.rs`). They are read once a frame, only while the compass, the view cone or the turning needs them, and that asks nothing of the game's own code. When they cannot be read, the last direction counts for the compass and the turning, and before there was one, where the character looks.

## Compass

A bar with the directions 90 degrees to each side of where the camera looks (`core/src/compass.rs`). It is off at the start: the eye beside "Compass" on the page "General" of the settings turns it on, or `//rmap compass`. The minimap has an eye too, and can be switched off in the same way. With both off nothing is drawn.

| | |
|---|---|
| who is on it | Monsters, the party and your own pet, by the rules of the dots above: only who has a dot on the map that you are on. NPCs, other players and the alliance never, also not with a watched name or as the target, only while you track one. The switches of the layers do not count here. |
| the target, a watched name, the tracked one | The same marks as on the maps. Whoever has one lies above the others, then whoever is closer. |
| tracked | Shows at any distance. When it is not in front of the camera it waits at the nearer end, with a small arrow. Nobody else does. With `tracking_continuity` tracking ends when its live dot shows here, too, but not for an NPC. |
| higher and lower | Near the upper edge is 10 yalms or more above you, near the lower edge below. Of the tracked one nobody knows the height before the server's first packet. |
| closer | Larger. From 50 yalms on nobody gets smaller. |
| the mouse | Says the name. The compass never takes a click, but in the edit mode. |
| where it is | Over the game's interface, also while the minimap is under it: the renderer draws it at the end of the scene (`DrawList::over`). It is faint while a menu of the game is open, and away while the full map is. |

### The game's own compass

"Hide the game's compass" in the settings, or `//rmap hidecompass`, takes away the compass at the lower left with its clock and position. It is off at the start, belongs to the player and not to a theme, and `rmap hide` does not change it. The minimap has a clock and a position of its own, which chat says once if the clock is off there.

**This is the only part that writes into the memory of the game**, and all of it is in `game/src/hide_compass.rs`: 16 bits, how far from the left the compass is. No code of the game is changed or called.

- Switched off, nothing is written, and nothing is read either.
- The place is found by three pieces of the game's code, each of which must be there exactly once. Two of them lead to the address, which must be the same. In every frame the object is looked up again and all of its values that we know are checked.
- The number is written once, and then only after the game has set it anew, which it does right before it shows the compass.
- When something is not as expected, nothing is written, the switch says "Not available", and chat says why once if the switch was on. With the switch off, `//rmap hidecompass` says it. The choice stays for the next start.
- When another addon moves the compass while it shows, the map stops and that addon wins. An addon that changes the pieces of code above, as CompassLoc does, makes the switch "Not available" if it was there first.
- The old place comes back when the switch goes off, the addon unloads or has an error, or its side in the launcher is silent for 3 seconds, and only if our number is still there.

## Widescan and tracking

The full map has a button for the game's widescan, above "Locate me". **This is the only thing that the addon ever sends to the server:**

| packet | when |
|---|---|
| `0x0F4`, scan | a click on that button |
| `0x0F5`, track | a click on somebody whom the last scan has found, on the full map: on the scan dot, or on the live dot that has taken its place. Not on a live dot with `tracking_continuity`, see below |
| `0x0F6`, stop tracking | a second click on the same one; and once by itself with `tracking_continuity` |

There is no command and no key for it, no timer and no second try. `Order` in `core/src/packets.rs` is the only thing that can be sent, and only `scan`, `click` and `arrive` in `core/src/scan.rs` make one. `core/tests/scan.rs` checks that. Packets are read and never changed or kept.

| | |
|---|---|
| the button | Rests 10 seconds after every scan, whoever made it: we, the game's own menu or another addon. Zoning, closing the map and a reload of the addon do not end that. It does nothing where the game would not open its own map window: a zone that is not in the game's list of maps, a Mog House, or while you stand on something that moves (`lists` and `in_mog_house` in `game/src/client.rs`, `is_moved` in `game/src/crowd.rs`). Nor where this addon has no map yet. |
| the results | Hollow dots, on the full map and the minimap, also of a scan from the game's own menu. They are placed from where you stood when the scan was sent. A scan says nothing about the height, so they show on the map that you were on, and nothing says on which floor they are. The live dot of the same character takes their place, and can be clicked just as well: until the next scan or zone, also when the results have faded, but then only those with a name. A live dot that the last scan did not find has no click. The switches of the NPCs and monsters count for them too. |
| the circle | How far the scan reached, where you stood. It stays there. After 10 seconds it fades with the results, and after 60 both are gone; a new scan and zoning end them at once. |
| how far | 150 yalms with every job at any level. No source has another number for towns, fields or dungeons at this range. Square Enix gave all jobs the first range of a Ranger [in December 2013](https://forum.square-enix.com/ffxi/threads/38764) (fifth post), without a number; 150 is from [this page](https://wiki.ffo.jp/html/2869.html). A Ranger from level 20 and a Beastmaster from level 60 reach farther, also as the sub job, by that page and [BG-Wiki](https://www.bg-wiki.com/ffxi/Wide_Scan): `RANGES` in `core/src/scan.rs`. BG-Wiki also has 50, 65 and 100 yalms for the other jobs, which is what a Beastmaster had before 2013. On the retail server a Black Mage found somebody 153.5 yalms away, so the numbers may be a little low. When a scan finds somebody beyond its circle, the circle grows to them. It never gets smaller, as an empty border proves nothing. It is a help only; the server decides whom it finds. |
| tracking | The tracked one has a crosshair, on the minimap too, and an arrow at its rim when it is farther away. It moves with the server's packets. It ends when the server says so and with the zone. Tracking from the game's own menu shows the same. |
| `tracking_continuity` | "Stop tracking when in sight" in the settings, off at the start. When the live dot of the tracked one shows, tracking ends, and that dot has the ring of a watched name until it is gone. Only that one, and it is not written into the list of names. A click on the live dot of somebody whom the last scan has found gives it that ring at once and sends nothing; another click takes the ring away, and so does turning this off. |

The game's own compass and menu do not show tracking that began here, as the game only follows what its own menu has started. When a click here ends or replaces tracking from the game's menu, the game does not hear of it either: its arrow stays until its Wide Scan has asked once whether to stop tracking, or until the zone ends.

A name watch ignores all of this: no ring, no sound, no other look for results of a scan.

## How the maps look

Each zone has a tone, such as that of the [S] zones or of Dynamis ([SPEC 47](../../docs/mapgen/SPEC.md)). The index of the pack says which, and a map is in the colours of its tone. `map.toml` of a theme has a **look** for the maps, and `map-dynamis.toml` and four more files one for each tone. `core/src/map_look.rs` reads them, and [`GUIDE.md`](themes/GUIDE.md) says what each colour is for.

- **Another look** is a few style rules that are laid over a map before it is drawn. `mg compose-addon` gives each shape the name of its colour as a class, `fill-water` or `stroke-wall`, also when it is a mix of several, and `raster/src/map_look.rs` makes a rule for each name in the map whose colour is another one. So no map is made twice. Our own look needs no rule, and its tiles are the same ones as without all this.
- **A theme with a `map.toml` and no file for a tone** looks the same in that tone. One without any has all of ours. Trees, rocks and mountains can go; nothing can hide a wall, water, stairs or an arrow, and none of these colours can be see-through.
- **Each tile knows its look** by a number (`TileKey::look`). Two widgets with the same look have the same tiles. With different ones the tiles of the other look are drawn when its map comes up: the thread has one map and one paper in memory at a time, and the number of textures stays the same, so different looks cost time and no textures. A picture of a theme stays in memory as its file, 2 MB at most, until four other looks came after it.
- **The old paper** is in the pack, one picture for each tone. The tile thread lays it over each tile once (`raster/src/paper.rs`), as shares of the look's `paper`: so its stains go along with every colour. It turns and zooms with the map and costs the game's thread nothing. It lies over all that is drawn into the tile but a hand-drawn route. The route, names, markers and dots lie on top of it and stay as clear as before.
- **A theme can have a picture in its place**, or none: `[background]` in `map.toml`, a JPEG of 1024 by 1024 pixels and 2 MB at most in its folder `pictures`. Its size is looked at before it is unpacked, and it is read when the theme is, so a broken one is heard of in chat and leaves a flat colour. Where it is lighter than its middle colour it brightens towards white, so that a dark picture with stars keeps them. The file stays in memory, unpacked only as the paper is.
- **Beyond the map**, and until a tile is there, the same sheet is drawn from four tiles without a map, mirrored at each edge so that the edges fit (`core/src/paper.rs`). A zone without a map shows this sheet alone.
- **What lies beside the maps** has its colours in the same file: the names, the strips with letters, the light rims around names and the view cone. Header, panels, markers and dots have the theme's colours everywhere. Only their pictures can be others in some zones, from a folder such as `icons-dynamis`.
- **Memory:** only the paper of the tone that shows, 5 MB on the tile thread and four textures of a tile's size, 4 MB together. They go to the graphics card one in a frame, as tiles do.
- **Without it:** when a paper is missing or damaged, its maps lie on the flat colour, and `error.log` has one line about it. A pack whose format is not that of the DLL is not used at all, and chat says so.
- **Hard to read** is for the author to judge. `rmap theme zip` has a line for walls, names and dots whose contrast is below 3 (`raster/src/readable.rs`), and makes the zip all the same.

"Background picture" in the settings and `rmap paper` turn both off. The colours stay.

## Pins

Players put them on the maps: a symbol in one of four colours, a number from 1 to 9 and a name. "Add a pin" is in the menu of a right click on an empty spot of the full map, "Edit the pin" and "Delete the pin" in that of a pin. A new pin waits for its name at once, so that nothing of it lands in the game's chat. That also works while a menu of the game lies over the full map: the window of the pin lies over that menu, which gets no key until the name is written and no click on that window. A menu that the game opens later closes the window. The window of a pin has no "Cancel": the pin changes with every choice. While it is open, the pin can be dragged. The minimap shows pins and cannot change them.

| | |
|---|---|
| over and under | A pin lies over markers and dots, and under you, the party, the alliance and your target. |
| its name | Beside it, where there is room at that zoom, after the names of the map; the same rule places both (`Labels::room`). Else it shows under the mouse. The minimap has no names. |
| how many | 200 on one map, 2000 on all of them. Then "Add a pin" is grey and says that there is no room. |
| a name | At most 32 letters: those of the western and central European languages, U+0020 to U+017E, which our fonts have. Others are left out when they are typed or pasted, such as Japanese ones. |

**The file** is `pins.toml` in the players' folder, one for all characters. It is meant to be read and changed by hand:

```toml
pins = [
    # Lower Jeuno
    { zone = 245, map = 0, at = [-20.5, 13], symbol = "tough", colour = "red", number = 3, name = "Leaping Lizzy" },
]
```

- **The place** is in the game's own coordinates, east and north in yalms, so a map that is drawn again does not move it. `symbol` is the name of the picture without `pin-`; `colour`, `number` and `name` can be left out.
- **Two games at once:** nobody writes the pins that they have, only what they changed, onto the file as it is at that moment (`core/src/pins.rs`). Between reading and writing the file `pins.lock` is locked, for all games on the computer. When one deletes a pin that the other changes, it stays; when both change the same one, both versions stay.
- **It is written** a second after a change, to a new file that replaces the old one. While it cannot be read, its last pins show and nothing can be changed. A file that is empty, or that is not UTF-8, counts as that. When it has a mistake, chat names the line, and what is right counts; before the next change it is copied to `pins with mistakes.toml`. `pins before.toml` is as the file was before the first change since the map was loaded. `reset` and updates touch none of them.
- **The pictures** are `pin-*.svg` in the theme, with the numbers as paths. A symbol is cut out around its number when it is drawn (`raster/src/art.rs`). Only the combinations on the map that shows are made, on a texture of their own, with the letters that the names of its pins need; without pins there is none.

**While a name is typed** the game, the launcher and other addons get no key (`game/src/keys.rs`). No launcher can do that for us, so a hook takes the messages of the game's window, and two functions in DirectInput's table empty what is read from the keyboard. Both only work while the drawing thread says in each frame that somebody types. So the keys are the game's again when the window closes, in whatever way, and also when the map fails or is unloaded. Each press belongs to one side until its release: somebody who walks while they click into the field goes on walking. Text comes from Windows, with the player's keyboard layout, accents and AltGr; an input method such as the Japanese one does not work there. Ctrl+V pastes one line. Windows' own keys, Alt+Tab, Alt+F4 and Alt+Enter work as always. When the picture stands still for more than three seconds, the keys go back too. `tests/standin` checks this, but not accents, AltGr and the keys that change the window; they are in `tests/BY-HAND.md`.

## Right-click menu

| right click on | the menu has |
|---|---|
| the map | add a pin, centre here, copy the position |
| a pin | edit it, delete it |
| an exit | open that map; grey when there is none yet, or when it is the one that shows |
| a marker | show its details, hide its layer |
| a dot | watch this name, or stop watching it |
| any of them, below a line | the layer switches, the three ways to turn the minimap, the minimap is locked, the settings |

A choice closes the menu, and so do Escape and a click beside it, which does nothing else. While it is open, every left or right click is the map's, but for those on a window of the game that lies over the map. Everywhere but on the open full map, the settings and the edit mode's own window a right click stays the game's, on the minimap too.

`[entries]` in the full map's theme has the entries and their order, `[menu]` in the theme the look, and `data/words.toml` the texts. `core/tests/menu.rs` holds the rules. The clipboard belongs to a short-lived thread of its own (`game/src/clipboard.rs`), and when another program holds it, nothing is copied.

## Themes and settings

A **theme** is the look of one **widget**: of the minimap, of the compass, or of the full map, whose window, settings and edit mode follow the same one. A **theme pack** is a folder with themes that go together, and a **theme package** is a zip or a folder with one pack or more. [`GUIDE.md`](themes/GUIDE.md) shows how to make one.

| | |
|---|---|
| `themes/paper/` | our package `paper`, with a pack of the same name. It uses what every theme can use, and has everything that a theme can set written out |
| `themes/paper.zip` | the same as a zip, which is inside the DLL. After a change in the folder: `KEEP=1 cargo test -p rm-raster --test paper` makes it anew. A test fails when it does not match |
| `themes/midnight/`, `blueprint/`, `dark-clean/` | three more of ours, with other colours for windows and maps, each with its zip like `paper`. The clouds and stars of `midnight` come out of [`tools/addon/sky.py`](../../tools/addon/sky.py), from random numbers alone |
| `themes/game/` | windows that look like the game's own windows around the maps of `paper`, see below. Its colours are numbers that go with those windows, and its pictures are drawn for it: no picture and no file of the game is in it |
| `data/themes/` of a player | `GUIDE.md` and the folders of our five packages, to read and to copy from |
| `data/words.toml` | everything that is written on the screen besides the names on the maps; what the chat says is in the code |
| the player's `themes/` | packages of others: `addons/remapster/themes` on Windower, `config/remapster/themes` on Ashita |
| the player's settings | `<Character>.toml` has what that player changed, and only that; `default.toml` what goes for all characters; `my-words.toml` other words |

- **Each value and each file** comes from the nearest place that has it: the widget's folder in the pack, the pack, the same two of its `base`, ours. Only the pictures for some zones, such as those in `icons-dynamis`, go before all of these. `raster/src/look.rs` puts a theme together, and `core/src/theme.rs` reads the values.
- **When a theme cannot be used** `paper` of the player's folder has its place, and when that cannot be used either, the zip inside the DLL. A theme fails when its package, its pack or a `theme.toml` cannot be read; a single wrong value costs only itself. The console of Windower says which file and why. Ashita has none for plugins, so there it is in its log, in the folder `logs`. "Ours" in the line above is always the zip inside the DLL, whatever the player made of theirs.
- **`paper.zip` in the player's folder**, and the other four beside it (`SHIPPED` in `raster/src/look.rs`), are written at the start, each if there is no package with its name, as a zip or a folder (`raster/src/ship.rs`). A newer version of the addon replaces it only if nobody changed it: `shipped-themes.toml` beside the settings has the hash of the one that was written last, and `shipped-midnight.toml` and so on have those of the others. Two games can start at once.
- **What a player did** wins over the theme. Where the minimap is and how large, and which buttons show, goes along to every theme; where a button is, is remembered for each one.
- **Packages come from anybody**, so they are read with limits. `raster/src/zip.rs` refuses a whole zip for a single wrong thing in it, `raster/src/svg.rs` looks at each picture, and nothing leads out of a package. `raster/tests/fuzz.rs` tries thousands of broken ones, and says how to do that for an hour.
- **With the same look for the minimap and the full map** their pictures are on one texture, as when there was only one look. The compass always has its own. With two different ones there are two. So there are when they do not fit on one: the tile thread counts what had no room (`left_out`), and the core asks again for one each (`core/src/sheets.rs`). What does not fit on its own one either is missing, and chat says so once.
- **A new widget** needs an entry in `core/src/widget.rs`, a folder with a `theme.toml` in our pack, the values and the pictures that only it has (`ONLY` in `core/src/theme.rs`, `Icon::ALL` in `core/src/sheet.rs`), its rows in the settings (`core/src/panel.rs`), and its drawing.
- **A change shows** within a second or two. The tile thread looks at the times of the files once a second.
- **With a mistake** in a file the last good version stays, and chat names the file, the line and what to write. When the map starts there is no last good version, so then everything that is right counts.
- **The settings are written** a second after a change, to a new file that replaces the old one. A file that somebody else changed meanwhile wins. One that cannot be read is never written over, and one with mistakes is copied first.
- **An update** replaces `data/`, and never touches the settings and the player's `themes/`, besides those packages of ours in it that nobody changed.

**The theme `game`** looks like the windows of the game, in the window type that the player has chosen there under Config, Windows, Shared.

- **The pattern and the frame** come out of the player's own files `ROM/0/14.DAT` to `21.DAT`, one for each of the eight types, while the game runs. They are only read, on the tile thread, and nothing of them is kept on the disk. `raster/src/skin.rs` knows how such a file is made, and `game_file` in `game/src/win.rs` finds it in the folder that `FFXiMain.dll` was loaded from.
- **A mod of these files** counts when it is in the game's folder. XIPivot has its files elsewhere, and hands them out when the game opens one. We open them with the same call and the same way of writing the path, so that they should come through, but nobody has tried that with XIPivot yet.
- **Without the file**, or with one that is damaged, of another kind or larger than 1 MB, the windows are flat and have the colours of the look. The log says so once. A file that could not be read is tried again when the theme or the window type changes.
- **The window type** is setting 18 of the game. No launcher tells it, so `window_type` in `game/src/client.rs` reads that one number in each frame, from where the game's own code looks for it. It counts only if the entry has the right number and the right smallest and largest value. If an update of the game moves it, the theme has the look of type 1. Nothing is ever written or called there.
- **Its packs** are `game`, which is type 1 and what all have together, and `game-2` to `game-8`. The first one takes the others by itself (`usable` in `raster/src/themes.rs`), and no list shows them.
- **The maps** look as in `paper`, in all eight types and in all kinds of zones. The packs have no `map.toml`, so they get ours. `paper-map` below `[game]` does the same for what lies on the maps, which has its colours and its font from `theme.toml`: dots, the arrow, ways out, pins and the letters of the ruler. `on_map` in `core/src/theme.rs` says where a value comes from, and `map_css` colours the pictures.
- **Beside the sheet**, where the full map shows more than the map has, the window goes on (`beside` in `core/src/window.rs`). In our other themes the paper goes on there. Our windows are solid, also where those of the game let the scene through, as they lie over a map.

**The size of the interface** is one number for everything of ours: "Interface size" on the page "General" of the settings, `//rmap size 80`, or `interface-size` at the top of a settings file. It goes from 50 to 150 percent and is 75 at the start. `core/src/scale.rs` is the only place that makes a scale of it and of the height of the screen, and `core/tests/size.rs` checks that all that shows and all that can be clicked follows.

- **What follows:** the minimap with its buttons, the compass, all windows and menus, text, names, markers, dots and pins. The size of the minimap that a player has set is that at 100 percent, and so are all sizes in a `theme.toml`.
- **What does not:** the maps themselves, so a smaller minimap shows less of the map and not a coarser one. The distance of the minimap and the compass from the edges of the screen stays as well. A larger minimap never goes over the far side of the screen.
- **The smallest size** depends on the screen, as text has to stay readable: 100 percent at 720 lines, 80 at 900, 70 at 1080, and 50 from 1440 lines on. A smaller one in a file is kept for another screen, and this one shows its smallest.
- **A change** needs no reload. The sheets are drawn anew for the new size. Until one is there, its widget goes on in the old size, so what shows and what can be clicked are always the same. The old texture is let go before the new one is made.

**The settings** have four tabs: "General" for what counts for everything, and one each for the full map, the minimap and the compass. The button at the top right of the minimap opens them, and the player can switch it off on the page "Minimap". "General" shows the widgets as the player has them. Each other tab shows its own widget alone, also one that is off. That is only how it looks: `Open::only` asks the open tab in every frame, and nothing of it is kept, so no crash or reload can change what the player has. A new option is one more line in `PanelState::rows` of `core/src/panel.rs`: the panel measures itself, and its rows get lower on a screen where the highest tab would not fit.

**The edit mode** is the only way to move the minimap, its buttons and the compass with the mouse. It ends with "Done", Escape, a zone change, an event, a menu of the game, the full map, the settings, `hide`, `reset`, `share`, a logout and an unload. If a mouse button is still down when the addon is unloaded, the game gets its release: there is nothing left of us that could keep it.

What still is in code, and why:

| | |
|---|---|
| how fast things glide, zoom and fade, and when a dot is too old to show | They depend on how often the game tells us something. |
| which dots show, and 6 yalms for "higher up" | Rules of fairness, not of looks. No file can change what a watched name does. |
| where names go when they are close to each other, their leaders or walls | One set of rules for all maps; a wrong number hides names. |
| the shapes of the maps, and the fonts and sizes of the names on them | They are in the maps' files. |
| the range of the interface size, and the smallest that a screen can have | Below it nobody could read the smallest text. |
| a few distances in the header, the settings and the edit mode | They follow from the sizes of the text and icons, which the theme has. |
| the file name of each icon | The theme has to find them somehow. |

## Threads

| thread | does | never |
|---|---|---|
| the game's drawing thread | reads the characters and the target, runs the core, uploads finished tiles, draws | reads files, allocates in a quiet frame, waits |
| the launcher's thread | hands over the newest `Snapshot` and packets, sends what a click asked for, answers mouse and key events, prints chat | draws, waits |
| a thread for one copy or paste | puts the position on the clipboard, or reads the text for a pin's name from it, then ends | is waited for |
| a thread for one entry of the log | writes it, then ends | is waited for |
| the tile thread, lowest priority | files, unpacking, resvg, laying the paper over the tiles | touches Direct3D |

The game moves its characters on the thread that draws, before it calls Present. So they are read in our hook on Present, where none can change or go away. Windower runs Lua on a thread of its own, which must not read them.

The number of the map is asked for on the drawing thread too, for the player as for everybody else (`client::current_map`). The game keeps the floor that it looked for last in one place, for whoever that was, so on Lua's thread the number can be that of somebody else's floor. In Pso'Xja Windower's `get_map_data` gave the number of another floor for up to a second at a time, while the player stood still. That answer counts only when the DLL does not know this version of the game.

The threads share the slots of `core/src/swap.rs`, whose locks are only ever tried, a few single numbers, and the keys while somebody types a name. Only the thread of the clipboard may wait for those. After a quick reload of the addon, the new tile thread waits until the old one has written the settings.

## How the parts fit

```rust
// core, on the drawing thread
Core::new() -> Core                                    // shows nothing before `Done::Files`
core.done(Done)                                        // what the tile thread finished: the files, too
core.chat() -> Option<String>                          // for chat, after an action
core.act(Action)
core.hear(&Heard)                                       // a packet of a widescan or of tracking, with where the player was
core.scanned(ago: f64)                                 // a scan before this core was there
core.name(impl Fn(u16) -> Option<Name>)                // what the game calls the ones that a scan has found
core.order() -> Option<Order>                          // what a click wants to send to the server
core.crowd(&Crowd)                                     // each new list of the characters that the game shows, before `frame`
core.moving(&Moving)                                   // how the doors stand, before each `frame`
core.games_windows(Option<&[Rect]>)                    // where the game's windows are, before each `frame` with a menu open
core.device_lost()                                     // every texture is gone: ask for all of it again
core.frame(seconds: f64, screen: [u32; 2], &Snapshot, &mut DrawList)
core.wanted() -> Option<Wanted>                        // only when it changed
core.hits(&mut Hits) -> bool                           // where the buttons are; true and written only when it changed
core.on_top(&Snapshot) -> bool                         // over the game's interface or under it; asked before each `frame`

// core, on the launcher's thread: answers at once from the last `Hits`
Mouse::default().event(&Hits, MouseEvent) -> Answer    // { used: bool, action: Option<Action> }
Keyboard::default().event(&Hits, taken: bool, KeyEvent) -> Answer    // Ashita only; also a gamepad's back button

// raster, on the tile thread
Worker::new(Folders { maps, themes, settings }) -> Worker
worker.step(&Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done>   // one piece of work; None: nothing to do
worker.finish(&Wanted)                                 // the last step: writes the settings
```

For developers, `rmap who` lists the characters on your map that the core got from the game: index, kind, group, distance, map and name, ten at a time. `rmap who 11` goes on from the eleventh. It says nothing about who was left out, on another floor or hidden. `rmap who doors` does the same for the doors, lifts and ships of the zone that the game has in its table, the nearest first: index, kind, the name in the game's files, name, status, whether the game knows it now, and distance.

After an upload the renderer sends the pixels' memory back to the tile thread, where `spare` hands it out again.
