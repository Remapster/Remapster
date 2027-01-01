# Remapster maps as DATs

Our maps in the game's own map window, the one that opens with `/map`. It is not an addon: the game shows our maps in place of its own. It works without [the addon Remapster](../README.md), and beside it.

**This is a beta.** Please [tell us](https://github.com/Remapster/Remapster/issues) when a map is wrong.

You need [XIPivot](https://github.com/HealsCodes/XIPivot/releases) by Heals, which gives the game other files without changing its own, and about 2.7 GB of room on your disk. We tested with these two versions:

| you play with | XIPivot |
|---|---|
| Windower 4 | 0.4.7, `XIPivot_Windower_v0.4.7.zip` |
| Ashita v4 | 4.3.001, `XIPivot_Ashita_v4_4.3.001.zip` |

Then take `remapster-maps-dat-….zip` from [Releases](https://github.com/Remapster/Remapster/releases). It is about 1 GB, and the same file for both. The zips with `png` and `svg` in their names have the same maps to look at outside the game, and XIPivot cannot use them.

## Install

**Windower 4**

1. Close the game.
2. If you do not have XIPivot yet, unpack its zip into the folder `addons` of Windower.
3. Unpack our zip into `addons\XIPivot\data\DATs`. Make the folders `data` and `DATs` if they are not there. Afterwards there is a folder `addons\XIPivot\data\DATs\remapster-maps\ROM`.
4. If no line in `scripts\init.txt` loads XIPivot, add this one as the first: `lua load XIPivot`
5. Make a text file `settings.xml` in `addons\XIPivot\data`:

   ```xml
   <?xml version="1.1" ?>
   <settings>
       <global>
           <overlays>remapster-maps</overlays>
       </global>
   </settings>
   ```

   If it is there already, only put `remapster-maps` between `<overlays>` and `</overlays>`, with a comma before the next name. Where it says `<overlays />`, write `<overlays>remapster-maps</overlays>` in its place.
6. Start the game and open the map with `/map`.

`//pivot add remapster-maps` works too, but only until the game starts again.

**Ashita v4**

1. Close the game.
2. If you do not have XIPivot yet, unpack its zip into your Ashita folder, the one with `Ashita-cli.exe` in it.
3. Unpack our zip into `polplugins\DATs`. Afterwards there is a folder `polplugins\DATs\remapster-maps\ROM`.
4. Open the `.ini` file in `config\boot` that you start Ashita with. Below the line `[ashita.polplugins]` add `pivot = 1`
5. Make a text file `pivot.ini` in `config\pivot`:

   ```ini
   [settings]
   debug_log=false

   [overlays]
   0=remapster-maps
   ```

   If it is there already and lists other packs, add ours with the next number.
6. Start the game and open the map with `/map`.

## The maps look as before?

On Windower, `//pivot status` has to list `remapster-maps`. On Ashita, `/pivot query ROM/17/24.DAT` must not answer "no redirect, original file". If they do not, look at steps 3 to 5 again.

## Remove

Close the game, take `remapster-maps` out of `settings.xml` or `pivot.ini`, and delete the folder `remapster-maps`. In `pivot.ini` the numbers have to go on from 0 without a gap. The game then shows its own maps again: neither XIPivot nor this pack ever changes the game's files.

For an update delete the folder too, and unpack the new zip in its place.

## Known limits

- 25 maps are still the game's own, most of them overviews of several zones. They look darker than ours, as the game shows its own maps at half their brightness. `MAPS.txt` in the zip lists them.
- A zone without a map in the game has none with this pack either.
- In a few towns a sign lies over a name.
- The marker of your character can be up to 6 px off on a map of 2048 px, as on the game's own maps.
- Signs for home points, travel and shops are part of the picture. You cannot turn them off.
- If another pack has maps too, the first in XIPivot's list wins.
- We tested it on a private server with both launchers, and on the retail server with Windower 4, always with the game under Wine on Linux.

## Licences

All rights to the maps, markers and paper stay with Akaden and Spalose. You may play with this pack, and show it in screenshots, streams and videos of the game. For anything else ask first; `ART-LICENCE.txt` in the zip says more. Each file keeps 272 bytes of the game's own map file around our picture. They belong to Square Enix.

Not made or approved by Square Enix. FINAL FANTASY XI is a trademark of Square Enix. Use it at your own risk.
