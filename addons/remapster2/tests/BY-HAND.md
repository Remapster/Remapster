# What people have to test

The rest was tested under Wine. These four need a real computer. Install the package by the text inside it, `remapster2-install.txt`; if that text is unclear anywhere, note that first. On Windower type `//rmap`, on Ashita `/rmap`.

**Note for each test:** what `rmap version` says, the launcher, the version of Windows, the graphics card, the size of the game's picture and whether the game is in a window or fills the screen. After anything odd: a screenshot, and `error.log` if there is one.

## 1. Any Windows 10 or 11 (30 minutes)

| do | should happen |
|---|---|
| Unpack the zip. | Neither Windows nor the virus scanner complains. If one does, note its exact words. |
| Load the map in a town. | The minimap appears within a few seconds, sharp, and the arrow is where you stand. |
| Walk from Southern San d'Oria through Northern San d'Oria to Port San d'Oria. In Castle Oztroja, or another place with several maps, go up or down. | The map changes with you. Many zones have no new map yet: there the minimap stays away, and that is right. |
| Talk to somebody, and open a shop. | The map is away during a talk and comes back at its end. |
| Alt+M, drag, wheel, a click on an exit, a right click, Escape. | The full map opens, moves, zooms, shows the map behind the exit, opens a menu, and closes the menu first and then the map. The camera does not turn meanwhile and works right afterwards. |
| Zoom the full map in and out and drag it into each corner. Copy the position of a few places with a right click. | The letters and numbers at its edges stay in sight, go with their cells and never jump. They say the same as the copied position. |
| Go from a town to an [S] zone and to Dynamis, with the full map open just before and right after. Then turn "Old paper" off and on in the settings. | The paper and the colours beside the map change with the zone. No edge shows where the map ends, and nothing stalls. |
| Alt+Tab out and back, ten times. Once with the full map open, once with a mouse button held. | The game and the map are as before. No key or button stays stuck. |
| Lock Windows (Win+L) and come back. Let the screen go to sleep once. | The same. |
| If the game runs in a window: change its size, move it to another screen, one with other scaling if you have it. | Clicks still land on the buttons. The map is not stretched more than the game itself. |
| Start two clients, both with the map. | Both work. Settings of one character do not show on the other. |
| Play for an evening. `rmap stats` at the start, every hour and at the end. | "The game uses" does not grow hour after hour in the same places. "The largest free piece" stays above 200 MB. The number of handles stays about the same. |
| Install a second time over the first. | Your settings are as before. |

## 2. A real gamepad (10 minutes)

| do | should happen |
|---|---|
| Ashita, XInput pad (Xbox): open the full map, press Back. | The map closes, and the game does not react. |
| The same with the map closed. | The game gets the button as always. |
| Ashita, another pad: open the full map, press its back button. | It closes. If not, try `/rmap pad 1`, `/rmap pad 2` and so on, and note the make of the pad and the number that works. |
| Windower, any pad: play with the map loaded. | The pad works as without the map. It does not close the map there. |

## 3. A weak graphics card (15 minutes)

An old laptop or a card built into the processor. Use the settings that you play with.

| do | should happen |
|---|---|
| Stand still in a busy town. Note the frames per second with the map, after `rmap hide`, and with the full map open. | No more than 1 frame per second between them. |
| Run and turn the camera for a minute, then the same after `rmap hide`. | No stutter that is only there with the map. |
| Open the full map and zoom all the way in and out. | It moves at once, and sharpens within a second or two. |
| `rmap stats` | Note the first line. The median should be under 100 us with the minimap. |

## 4. Losing the graphics device (5 minutes)

| do | should happen |
|---|---|
| With the game filling the screen, press Ctrl+Alt+Del and Escape. Then start another program that fills the screen, and go back. | The game comes back with the map. |
| If the game does not come back: the same without the map. | Note whether it comes back then. Under Wine the game itself does not survive this, with or without the map. |
