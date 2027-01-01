# What people have to test

The rest was tested under Wine. The first four need a real computer, the fifth and the sixth the retail server, the seventh and the eighth a real Windows. Install the package by the text inside it, `remapster-install.txt`; if that text is unclear anywhere, note that first. On Windower type `//rmap`, on Ashita `/rmap`.

**Note for each test:** what `rmap version` says, the launcher, the version of Windows, the graphics card, the size of the game's picture and whether the game is in a window or fills the screen. After anything odd: a screenshot, and `error.log` if there is one.

## Before each release (5 minutes, no game)

GitHub builds the DLL and never loads it, so everything in `crates/game` that needs a running game is tested only when somebody runs `tools/build.sh standin`. It must say "0 failures" each time. Among other things it checks that the map notices when another addon has removed its hook, as `lua reload bootleg` did, and says so in chat.

## 1. Any Windows 10 or 11 (30 minutes)

| do | should happen |
|---|---|
| Unpack the zip. | Neither Windows nor the virus scanner complains. If one does, note its exact words. |
| Load the map in a town. | The minimap appears within a few seconds, sharp, and the arrow is where you stand. |
| Walk from Southern San d'Oria through Northern San d'Oria to Port San d'Oria. In Castle Oztroja, or another place with several maps, go up or down. | The map changes with you. Every zone has one. |
| Talk to somebody, and open a shop. | The map is away during a talk and comes back at its end. In a shop it stays. |
| Alt+M, drag, wheel, a click on an exit, a right click, Escape. | The full map opens, moves, zooms, shows the map behind the exit, opens a menu, and closes the menu first and then the map. The camera does not turn meanwhile and works right afterwards. |
| Turn "hardware mouse" off in the settings of the launcher, `0021 = 0` on Ashita. Move the mouse over the minimap, the full map, its menus, the settings and the edit mode. Hold the right button and turn the camera. Then the same with it on. | The cursor is over all of it, once and as always in the game, and away while the camera turns. |
| Click on the region, the zone and the map in the title of the full map. Turn the wheel over a long list and pull its bar. Close one with Escape, one with a click beside it and one with a second click. Choose a zone, then a map, then the arrow back and "Locate me". | The camera and the zoom of the game stay as they are. The arrow leads to the map before, and "Locate me" to you, as near as before. |
| Zoom the full map in and out and drag it into each corner. Copy the position of a few places with a right click. | The letters and numbers at its edges stay in sight, go with their cells and never jump. They say the same as the copied position. |
| Press the button beside the pin of the full map. Pull the window by its title into each corner of the screen, and make it as small and as large as it goes. Click and drag beside it. Load the addon again, then change the resolution. | The window follows the mouse without a stutter and stays on the screen. Its title and buttons never lie on each other. Clicks beside it go to the game, clicks in it do not. It comes back where it was, and at the other resolution all of it is on the screen. |
| Go from a town to an [S] zone and to Dynamis, with the full map open just before and right after. Then turn "Background picture" off and on in the settings. | The paper and the colours beside the map change with the zone. No edge shows where the map ends, and nothing stalls. |
| Set `scale = 2` and `plate = "disc"` below `[markers]` in the `theme.toml` of a theme in a folder; add `[markers]` at the end if it has none. Go through a town and to Dynamis, and open the full map in each. | All markers are large and lie on a disc, on both maps, and each still stands on its place. Change it back, and they are as before. |
| Add a pin by a right click on the full map. Type a name at once, without a click. Choose another symbol, colour and number, click into the field and type another one with your own keyboard: capitals, accents, @. Paste one with Ctrl+V. Press Alt+Tab twice. With Num Lock off, walk with the number pad while you click into the field. While you type, press keys that you have bound, and the ones that you walk with. | The name is as you typed it. The game does nothing, no bind fires, and you walk on until you let go. After Enter, Escape, "Done" or a click beside the field every key works again. Note each letter that does not come. |
| Open the big menu of the game, then click "Full map" on the minimap or type `rmap full`. The same while your character has fallen, and there with Alt+M too. | The full map opens over the menu and stays. Alt+M closes it. |
| Pin the full map and open the big menu of the game. Click on "Magic", go back, and click on "Status", which lies over our Close button. Turn the wheel over the menu. Then drag the map beside the menu and across it. The same with the minimap under the menu, and once with a larger interface, if you use one. | Each entry opens, and the map stays open and as it was. Beside the menu the map moves, also when the mouse goes on over the menu. |
| With the big menu of the game open and the full map under it, add a pin a little to the left of the menu, so that its window reaches over the menu. Type a name with arrows and Enter, and choose the symbols over the menu. | The window of the pin lies over the menu and takes the clicks on it, the name is whole, and the menu does not move. After Enter its keys work again. |
| Type `rmap full` twice into the chat line, with no menu open. The same with the full map pinned, and with the big menu open. | Once opens the full map and once more closes it. |
| Hold a key to walk, click into the name field, and let go. Alt+Tab out while you type, and back. Zone while the field is open. | No key stays stuck. |
| Alt+Tab out and back, ten times. Once with the full map open, once with a mouse button held. | The game and the map are as before. No key or button stays stuck. |
| Lock Windows (Win+L) and come back. Let the screen go to sleep once. | The same. |
| `rmap rotate camera`. Turn the camera slowly and quickly, run, look through the character's eyes, look straight down, and go through an event. Then the same with `rmap rotate you`. | What the camera looks at is up on the minimap, and the arrow shows where the character looks. The map turns smoothly and never shakes. In the event it keeps its last direction. |
| Stand in a town and turn the camera until somebody is just at the left edge of the picture, then at the right one. Once in a window of another shape, and once with your addon that changes the view, if you have one. | Their dot is at that side of the view cone. |
| In the settings, on the page "General", click the eye beside "Compass". Turn the camera while the character stands still, look through its eyes, walk with a monster near you, and go through an event. | North on the compass is north, whatever the character does. A monster in the middle of the picture is in the middle of the compass. Nothing jumps. |
| If the game runs in a window: change its size, move it to another screen, one with other scaling if you have it. | Clicks still land on the buttons. The map is not stretched more than the game itself. |
| Click the button at the top right of the minimap. Go through the four tabs, then close the settings on the last one. Do it again, and load the addon again while the tab "Compass" is open. | "Full map", "Minimap" and "Compass" show only that one, also the compass while it is off. After that all shows as before. |
| In the settings, on the page "General", click the arrows of "Interface size" down to the smallest and up to 150%, with the full map open and without it. | Everything of ours follows at once and stays sharp, and the arrow stays under the mouse. Nothing blinks. |
| Start two clients, both with the map. | Both work. Settings of one character do not show on the other. A pin that one adds shows on the other within a few seconds, and none is lost when both add some. |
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

## 5. Widescan on the retail server (20 minutes)

We tested it mostly on a private test server, which has its own rules. The button is on the full map, at the left above "Locate me". Scan by hand only, and not more often than you would from the game's menu.

| do | should happen |
|---|---|
| Scan in a field, with the game's own Wide Scan window closed. | Hollow dots and a circle around you within two seconds. The game itself shows nothing. The button counts down from 10. |
| Compare with the game's own Wide Scan a moment later. | The same creatures, at the same places. The map shows this scan too, and the button rests again. |
| Look at the farthest dots. Do so with a job of level 1 to 19, one above, a Ranger or Beastmaster, and one of these two as sub job, in a town, a field and a dungeon. | They reach about to the circle and not beyond. It grows to whoever is farther away, so note when one lies right on its line, with the job, both levels and the zone. |
| The same with level sync. | The circle goes by the level that you are held to. |
| Click on a hollow dot, walk around, then click it again. | A crosshair, which moves with the creature. It is gone after the second click. |
| Scan, then click on the full dot of a creature near you, and click again. Do so once more with "Stop tracking when in sight" on. | A crosshair, gone after the second click. With the setting a ring instead, and the game tracks nobody. |
| Track somebody with the game's own menu, and stop it there. | The map shows the crosshair and takes it away. |
| Track with the game's menu, then stop it by a click on our map. | The arrow on the game's compass may stay. Note whether it does, and what the game's Wide Scan says the next time. |
| Turn on "Stop tracking when in sight", track somebody far away and walk there. | When its own dot shows, the crosshair goes and a ring comes. When the creature is gone, so is the ring. |
| Open the full map on a ship or a lift while it moves, and in a zone where the game says "There is no map for this area." | The button is grey wherever the game does not open its own map. Note each place where the two differ. |
| Scan, zone at once, and open the map. | No dots and no circle from the zone before. The button still counts down. |

## 6. The game's own compass (20 minutes)

On the retail server, and on a real Windows with each launcher that you have. This is the only thing that the addon writes into the game. If the game closes at any time, note what you did last and whether it also happens with the switch off.

| do | should happen |
|---|---|
| Load the map and do nothing else. | The game's compass is at the lower left as always. |
| In the settings, on the page "Compass", turn on "Hide the game's compass". | The compass, its clock and its position are gone at once. If the clock on the minimap is off, chat says where to turn it on. |
| If the switch says "Not available": | Type `rmap hidecompass`, and note the line in chat and what `rmap version` says. The compass has to be there and work as always. |
| Turn it off and on ten times. | Off, the compass is where it was, to the pixel. On, it is gone. |
| Zone five times, once into a Mog House. Talk to somebody, watch a cutscene, open and close menus and the log. | The compass never shows, not even for a moment. |
| Track somebody with the game's own Wide Scan, then stop. | Tracking works, and the map shows it. No arrow of the game stays on the screen. |
| `rmap hide`, then `rmap show`. | The game's compass stays away. |
| Unload the addon while the compass is hidden. Load it again. | The compass is back within a moment, and away again after the load. |
| Log out to the character list and take another character that has the switch off, then the first one again. | Each has the compass as that character chose. |
| Change the size of the game's window and of its interface, if you can. | The compass stays away, and is at the right place when you switch it off. |
| With FancyCompass or CompassLoc loaded, turn the switch on, and zone. | The game does not close and nothing flickers. Note whether the compass shows, what the switch says, and any line in chat. |
| Play for an evening with the switch on, then close the game as always. | No error, and the game closes as always. |

## 7. The theme paper (5 minutes)

On a real Windows, with each launcher that you have.

| do | should happen |
|---|---|
| Look into your folder `themes` after the first start. Delete `paper.zip` while the map runs, then reload the addon. | It is there after the start. The look does not change when it goes, chat says so once, and the reload brings it back. |
| Change a colour in `paper.zip` and reload. Then type `rmap reset`. | The other colour shows, and the file is still yours after a reload and a reset. |
| Put a text file with the name `paper.zip` into its place and reload. | The map looks as at the start. Chat has one line, and the console of Windower (on Ashita the newest file in `logs`) says which file and why. |
| Look for `midnight.zip`, `blueprint.zip`, `dark-clean.zip` and `game.zip` in your folder `themes`. Choose `midnight` for the minimap and `blueprint` for the full map, open and close the full map a few times, and go to Dynamis. | Each has its own colours at once or within a second, with no piece of the other look in it. Dynamis is violet on the minimap. |

## 8. The theme game (5 minutes)

On a real Windows, with each launcher that you have. The window type is in the game's menu under Config, Windows, Shared.

| do | should happen |
|---|---|
| Choose the theme `game`, open the full map and its settings, and compare them with a window of the game. | The pattern, the frame and the colours of our windows are the same. The map in them looks as in the theme `paper`. The list of themes has `game` once. |
| Go through all eight window types in the game. | The frame of the minimap and the compass follow within a second, the maps stay as they are, and nothing flickers. |
| Go to Dynamis, to a zone of the past and to Abyssea, if you can. | The maps have the shade that they have there with `paper`, and all names can be read. |
| Close the game, load it again, and look at the map before and after you take a character. | The type is right at the latest a second after the character is there. |
| With XIPivot or another mod that changes the windows of the game: look at both. | Ours look like the changed ones. Tell us either way, as nobody has tried it yet. |
