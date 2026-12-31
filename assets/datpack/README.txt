Remapster maps as DATs, beta, map data NUMBER

New maps for the game's own map window, the one that opens with /map. This is not an addon: the
game shows our maps in place of its own. XIPivot gives them to it, in Windower 4 or Ashita v4.

Made by Akaden and Spalose. Not made or approved by Square Enix. FINAL FANTASY XI is a trademark of
Square Enix. Use it at your own risk.

XIPivot never changes the game's own files, and neither does this pack. Take the pack out, and the
game shows its old maps again.

You need XIPivot by Heals, and about 2.7 GB of room on your disk. We tested the pack with these two
versions, from https://github.com/HealsCodes/XIPivot/releases
- Windower 4: version 0.4.7, XIPivot_Windower_v0.4.7.zip
- Ashita v4:  version 4.3.001, XIPivot_Ashita_v4_4.3.001.zip


INSTALL FOR WINDOWER 4
1. Close the game.
2. If you do not have XIPivot yet: download XIPivot_Windower_v0.4.7.zip from the page above, and
   unpack it into the folder addons of Windower. Afterwards there is a file
   addons\XIPivot\XIPivot.lua
3. Unpack this pack into the folder addons\XIPivot\data\DATs
   Make the folders data and DATs yourself if they are not there. Afterwards there is a folder
   addons\XIPivot\data\DATs\PACK\ROM
4. Open scripts\init.txt in your Windower folder with a text editor. If no line in it loads XIPivot,
   add this one as the first line:  lua load XIPivot
5. In the folder addons\XIPivot\data make a text file with the name settings.xml. It has to have
   these lines:
   <?xml version="1.1" ?>
   <settings>
       <global>
           <overlays>PACK</overlays>
       </global>
   </settings>
   If the file is there already, only put PACK between <overlays> and </overlays>, in the
   part <global>.
   Other packs there stay, with a comma between two names:  <overlays>PACK,XI-View</overlays>
   Where it says <overlays /> write <overlays>PACK</overlays> in its place.
6. Start the game with Windower, log in, and open the map with  /map

You can also type  //pivot add PACK  while you play. But XIPivot forgets that when the game
starts again, so step 5 is the one that counts.


INSTALL FOR ASHITA V4
1. Close the game.
2. If you do not have XIPivot yet: download XIPivot_Ashita_v4_4.3.001.zip from the page above, and
   unpack it into your Ashita folder, the one with Ashita-cli.exe in it. Afterwards there is a file
   polplugins\pivot.dll
3. Unpack this pack into the folder polplugins\DATs. Afterwards there is a folder
   polplugins\DATs\PACK\ROM
4. Open your boot file with a text editor. It is the .ini file in config\boot that you start Ashita
   with. Look for the line [ashita.polplugins] and add this line below it:
   pivot = 1
5. In the folder config\pivot make a text file with the name pivot.ini, or open the one that is
   there. It has to have these lines:
   [settings]
   debug_log=false
   [overlays]
   0=PACK
   If it already lists other packs, add ours with the next number.
6. Start the game with Ashita, log in, and open the map with  /map


REMOVE
Windower: close the game, take PACK out of addons\XIPivot\data\settings.xml, and delete the
folder addons\XIPivot\data\DATs\PACK
Ashita: close the game, take the line with PACK out of config\pivot\pivot.ini and number the
other lines anew from 0, without a gap. Then delete the folder polplugins\DATs\PACK


UPDATE
Close the game, delete the folder PACK, and unpack the new pack in its place. Do not
unpack it over the old one: a map that is no longer in the pack would stay.


GOOD TO KNOW
- Some maps are still the game's own. They look darker than ours, as the game shows its own maps at
  half their brightness. MAPS.txt lists them at its end, with the reason.
- Zones that have no map in the game have none with this pack either.
- Where many ways lead out of a map, the exits have numbers, and a box in a corner says where each
  one leads. When it is at the top right, the game's own menu covers it while you open the map. Our
  addon does not have this problem.
- In a few towns a sign for a shop or a home point lies over a name.
- The marker of your character can be up to 6 px off on a map of 2048 px. The game rounds its place,
  and does the same on its own maps.
- Markers for home points, survival guides, travel and shops are part of the picture. You cannot
  turn them off.
- If you have another pack with maps, such as an old one of ours, the first in XIPivot's list wins.
  Take the other one out, or put PACK before it.
- We tested it on a private server, with the game under Wine on Linux.
- The addon Remapster 2 draws its own maps and does not need this pack. You can use both.


WHEN SOMETHING GOES WRONG
- All maps look as before: XIPivot does not run or does not know the pack. Log in and ask it.
  Windower:  //pivot status  has to list PACK
  Ashita:  /pivot query ROM/17/24.DAT  must not answer "no redirect, original file"
- Windower says  failed to register overlay "PACK": the folder is not where step 3 says,
  or there is one folder too many, such as DATs\PACK\PACK
Please tell us which zone and which map it is, and send a screenshot of the map window. The number
of the map data is in the first line of this file.


LICENCES
All rights to the maps, the markers and the paper stay with Akaden and Spalose. You may play with this
pack, and show it in screenshots, streams and videos of the game. For anything else, such as a changed
pack or our maps in another one, contact the editors, Akaden and Spalose, first. ART-LICENCE.txt says
more. A program of our own, mapdat, made the files, under the Apache License 2.0.
Each file keeps 272 bytes of the game's own map file around our picture: names, sizes and the place
of the map. They belong to Square Enix.
All licences are in the folder licences.
