import json
W=lambda f,o:json.dump(o,open('out/'+f,'w'),indent=2,ensure_ascii=False)
W('replies.json',[{"id":"F004","reply":"fixed","text":"The halls that kept the name out of its place on the game map are gone (remark only-the-game-maps-halls). So it no longer needs the 4 px: it is on one line again, at 1183,676, 11 px above where the game map prints it, and lies whole between the grid lines y 576 and 704.","changed":["exit.zone_line:z764"]}])
W('handoff.json',[
{"id":"channel-water","for":["reviewer","cartographer"],"meant":True,"applies_to":{"box":[280,580,1852,1484]},"text":"The channels beside the walkways, the openings in the cross-shaped halls and the short pieces before the closed gates are filled as water. The data flags only small parts of them; the game map colours them green all along. The bare paper between the blocks is no channel and stays paper."},
{"id":"old-halls-gone","for":["reviewer"],"meant":True,"applies_to":{"box":[240,240,2048,1560]},"text":"By the remark only-the-game-maps-halls the water of all left-out halls is gone, and so are the water ring and the stairs of the round arena."},
{"id":"exit-labels-moved","for":["reviewer"],"applies_to":{"box":[100,520,1970,1425]},"text":"All five exit names moved back towards where the game map prints them, as the halls in their way are gone; four are on one line again. They stand up to 67 px off the printed place, to lie between two grid lines. The south-east one moved most: the game map prints it across y 1344. Its arrow is short, so that the name stands at the arrow's head."},
{"id":"exit-steps-left-out","for":["reviewer"],"applies_to":{"box":[840,1448,848,1456]},"text":"The few steps at the outer ends of the five exit tunnels are not drawn: they lie where the way fades out."}])
open('out/report.md','w').write("""# Rala Waterways, r0

No remarks for the decorator. The cartographer's remark only-the-game-maps-halls took many halls off the map, so water and names were done anew for what is left.

- Water: filled again from the new floorplan, up to the outer walls, also in the short pieces before the closed gates. The water of the left-out halls is gone, with the ring and the stairs of the round arena.
- Labels: the five exits, the only names on the game map. They are back near where it prints them, and all lie clear of walls and horizontal grid lines. Four are on one line; Eastern Adoulin in the south-east is on two, as on the game map.
- F004: fixed. The name has room on one line now, clear of the grid line.
- Stairs: none. The ways into the large halls have no lines across them in the texture, so they are ramps.
- Landmarks: the game map draws none.

Unsure:

- Eastern Adoulin in the south-east stands 67 px from its place on the game map, where a grid line would run through it.
- Plants grow in the four openings of the hall at 704-752, 1332-1380. They are drawn as water, like the game map; the tuft stencil is too wide for them.
- The steps at the ends of the exit tunnels are left out, as the way fades out there.
""")
