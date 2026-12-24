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

The DLL stays loaded until the game closes, also after an unload. To try a new build, restart the game.

## Threads

| thread | does | never |
|---|---|---|
| the game's drawing thread | runs the core, uploads finished tiles, draws | reads files, allocates in a quiet frame, waits |
| the launcher's thread | hands over the newest `Snapshot`, answers mouse events, prints chat | draws, waits |
| the tile thread, lowest priority | files, unpacking, resvg | touches Direct3D |

They share nothing but the slots of `core/src/swap.rs`, whose locks are only ever tried.

## How the parts fit

```rust
// core, on the drawing thread
Core::new(skin: &str) -> Result<Core, String>          // the text of data/skin.toml; an error names the line
core.done(Done)                                        // what the tile thread finished
core.act(Action)
core.device_lost()                                     // every texture is gone: ask for all of it again
core.frame(seconds: f64, screen: [u32; 2], &Snapshot, &mut DrawList)
core.wanted() -> Option<Wanted>                        // only when it changed
core.hits() -> Option<Hits>                            // where the buttons are, only when it changed
core.on_top() -> bool                                  // draw after the game's own windows: the full map, unless it is pinned
core.full_key() -> Option<Chord>                       // the key in the skin that opens the full map

// core, on the launcher's thread: answers at once from the last `Hits`
Mouse::default().event(&Hits, MouseEvent) -> Answer    // { used: bool, action: Option<Action> }

// raster, on the tile thread
Worker::new(Folders { maps, data }) -> Worker
worker.step(&Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done>   // one piece of work; None: nothing to do
```

After an upload the renderer sends the pixels' memory back to the tile thread, where `spare` hands it out again.
