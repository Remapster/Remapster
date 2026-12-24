# Remapster 2

A map addon for Windower 4 and Ashita v4. It draws the maps of [`zones/`](../../zones/README.md) in the game from their SVG, with one DLL for both launchers. Work in progress. The addon to use today is [`remapster`](../remapster/).

## Parts

| folder | what it is |
|---|---|
| `crates/core` | What to draw and what a click does. No unsafe code, no Windows, no files, no threads. |
| `crates/raster` | Draws map tiles, icons and text from SVG with [resvg](https://github.com/linebender/resvg), and reads the map pack. No unsafe code. |
| `crates/game` | The DLL: Direct3D 8, the hooks, both launchers, the threads. The only part with unsafe code. |
| `crates/preview` | Paints what the core wants drawn to a PNG, without the game. `rm-preview` alone lists its options, such as `--full` for the full map. |
| `windower/` | The Windower addon that loads the DLL. |
| `data/` | Layout and skin, icons, fonts. |
| [`tools/addon/`](../../tools/addon/) | Builds the map pack. |

## Build and install

```sh
tools/build.sh           # the DLL for both launchers, build/remapster2.dll
tools/build.sh test      # the tests that need no Windows; pull requests run these
tools/build.sh standin   # runs the DLL as both launchers in a small stand-in game, under Wine
```

The script says at its top what each needs. The maps come from [`tools/addon/`](../../tools/addon/README.md).

| | Windower 4 | Ashita v4 |
|---|---|---|
| the DLL | `addons/remapster2/remapster2.dll`, next to `windower/remapster2.lua` | `plugins/remapster2.dll` |
| `data/`, and the map pack as `maps/` | `addons/remapster2/` | `resources/remapster2/` |
| load it | `//lua load remapster2` | `/load remapster2` |
| commands | `//rmap` lists them | `/rmap` |

## Keys, commands and gamepad

| | |
|---|---|
| Alt+M | opens and closes the full map |
| Escape | closes the right-click menu; without one, the full map, unless it is pinned |
| right click on the full map | opens a menu for what is under the mouse |
| the gamepad's back button, only on Ashita | the same as Escape |

The game does not get a key that did something here. While you type in chat, all keys are the game's, and so they are while the map cannot show: in a cutscene, between zones, under an open menu and after `hide`. `data/skin.toml` has the key that opens the map.

On Windower the addon binds these keys, as `//bind` does: Alt+M while the full map can open or close, Escape while it would close the menu or the map. If you have bound one of them yourself, your bind is replaced and is gone afterwards. Name another key in `skin.toml` to keep it.

| after `//rmap` or `/rmap` | |
|---|---|
| `full` | opens and closes the full map |
| `close` | closes the full map |
| `pin` | keeps the full map open, or lets it go again; menus lie over a pinned map |
| `center`, `back` | shows where you are in the full map, or the map that it showed before |
| `in`, `out` | zooms the map that you see |
| `rotate` | the minimap turns with you, or north stays up |
| `lock` | the minimap lets clicks through to the game, or keeps them |
| `top`, `under` | draws the minimap over the game's interface or under it |
| `layer monsters` | shows or hides one of `travel`, `shops`, `npcs`, `monsters`, `players` and `party`: in the full map while it is open, else in the minimap |
| `watch Leaping Lizzy` | puts a ring around the dots with that name, in capitals or not, with quotes or without |
| `unwatch Leaping Lizzy`, `unwatch` | takes it away from that name, or from all of them |
| `show`, `hide` | turns the map on and off |
| `stats` | the time that the map takes on the game's drawing thread |
| `pad 9` | only on Ashita, see below |

An XInput gamepad needs no setup. Any other one sends its buttons as numbers, and the map takes button 9 for the back button. If yours has another number, say it: `/rmap pad 7`. Put that line into the script that Ashita runs at its start, after the one that loads the map, to keep it. Windower does not tell addons about gamepads, so there the full map opens and closes by key, mouse and command only.

The DLL stays loaded until the game closes, also after an unload. To try a new build, restart the game.

## Dots and markers

| | |
|---|---|
| on the map | Everybody whom the game shows near you and who is on your own map. When the full map shows another floor, it has no dots. A small arrow beside a dot: more than 6 yalms above or below you. |
| on the minimap's rim | Party members and your target, when they are farther away. Nobody else. |
| gone | Whoever is on another floor, or may be: a floor counts when the game has said it twice in a row. And whoever is not in the newest list. All of them, when no list came for a second. |
| a watched name | A ring around a dot that shows without it. No sound, no message, no mark on the rim, no dot of its own. |

The game's own memory says who is there, in the same way for both launchers. A character gets a dot only when the game shows it: `is_shown` in `game/src/people.rs` has each condition with its reason, and in doubt somebody is left out. If a new version of the game keeps its characters elsewhere, chat says so once and there are no dots.

The switches at the left of the full map belong to the full map; `layer` has those of both. `[layers]` in `data/skin.toml` says what shows at the start. `core/tests/dots.rs` holds the rules of the table.

## Right-click menu

| right click on | the menu has |
|---|---|
| the map | centre here, copy the position |
| an exit | open that map; grey when there is none yet |
| a marker | show its details, hide its layer |
| a dot | watch this name, or stop watching it |
| any of them, below a line | the layer switches, the minimap turns with you, the minimap is locked |

A choice closes the menu, and so do Escape and a click beside it, which does nothing else. While it is open, every left or right click is the map's. Everywhere but on the open full map a right click stays the game's, on the minimap too.

`[menu]` in `data/skin.toml` has the look, the entries and their order; `[menu.choices]` has the text and icon of each. `core/tests/menu.rs` holds the rules. The clipboard belongs to a short-lived thread of its own (`game/src/clipboard.rs`), and when another program holds it, nothing is copied.

## Threads

| thread | does | never |
|---|---|---|
| the game's drawing thread | reads the characters and the target, runs the core, uploads finished tiles, draws | reads files, allocates in a quiet frame, waits |
| the launcher's thread | hands over the newest `Snapshot`, answers mouse and key events, prints chat | draws, waits |
| a thread for one copy | puts the position on the clipboard, then ends | is waited for |
| the tile thread, lowest priority | files, unpacking, resvg | touches Direct3D |

The game moves its characters on the thread that draws, before it calls Present. So they are read in our hook on Present, where none can change or go away. Windower runs Lua on a thread of its own, which must not read them.

The threads share nothing but the slots of `core/src/swap.rs`, whose locks are only ever tried.

## How the parts fit

```rust
// core, on the drawing thread
Core::new(skin: &str) -> Result<Core, String>          // the text of data/skin.toml; an error names the line
core.done(Done)                                        // what the tile thread finished
core.act(Action)
core.crowd(&Crowd)                                     // each new list of the characters that the game shows, before `frame`
core.device_lost()                                     // every texture is gone: ask for all of it again
core.frame(seconds: f64, screen: [u32; 2], &Snapshot, &mut DrawList)
core.wanted() -> Option<Wanted>                        // only when it changed
core.hits(&mut Hits) -> bool                           // where the buttons are; true and written only when it changed
core.full_key() -> Option<Chord>                       // opens and closes the full map; asked once, at the start
core.on_top(&Snapshot) -> bool                         // over the game's interface or under it; asked before each `frame`

// core, on the launcher's thread: answers at once from the last `Hits`
Mouse::default().event(&Hits, MouseEvent) -> Answer    // { used: bool, action: Option<Action> }
Keyboard::default().event(&Hits, opens: Option<Chord>, taken: bool, KeyEvent) -> Answer    // Ashita only; also a gamepad's back button

// raster, on the tile thread
Worker::new(Folders { maps, data }) -> Worker
worker.step(&Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done>   // one piece of work; None: nothing to do
```

For developers, `rmap who` lists the characters on your map that the core got from the game: index, kind, group, distance, map and name, ten at a time. `rmap who 11` goes on from the eleventh. It says nothing about who was left out, on another floor or hidden.

After an upload the renderer sends the pixels' memory back to the tile thread, where `spare` hands it out again.
