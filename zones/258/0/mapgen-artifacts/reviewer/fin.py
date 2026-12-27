import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and clean: every walkway, drawbridge and exit is open, the halls fit the texture, and all five exits have their name and arrow. What is left is a label a few px too high, and points for the editors: water that fades and a wall that thins at the east frame, dark spots on pale lines, and halls cut off by the frame."
d['new']=[
{"role":"compose","cell":"O-2/d3","box":[1952,272,1984,360],"ids":["water.far-east-north","wall-tc441d","water.far-east-south"],"severity":"medium","category":"wrong","title":"Water fades to paper and a wall thins out at the east frame",
"text":"The channel water of the two north-east halls fades to bare paper in soft round patches at x 1984, about y 272-310 and y 470-520, and a little by y 1190-1270. The wall wall-tc441d thins to a point at 1984,272. The halls go on east of the frame, so nothing ends there: the water is a channel between walls, not open sea, and the decorator filled it up to the frame. It reads as a patch of dry ground. Right is the full water colour and the full wall width up to the frame. Also in: O-4, O-9."},
{"role":"data","cell":"O-6/d2","box":[1960,264,1984,1280],"ids":[],"severity":"medium","category":"missing","title":"Halls and tunnels are cut off by the east frame",
"text":"The surveyor's data has floor people reach as far as about map unit 533, while the frame ends at 512 and the drawn map at x 1984. Halls and tunnels in O-2 to O-10 are therefore cut through, and about 2 % of the reached floor is not on the map. The roles cannot change this. The game map draws nothing so far east, so the editors have to say whether another frame is wanted or the cut is fine."},
{"role":"compose","cell":"C-6/a2","box":[344,740,396,756],"ids":["wall-t5637e","wall-t1e6dd","ledge-8","wall-teb015","ledge-69"],"severity":"low","category":"design","title":"Pale lines show dark spots where they overlap",
"text":"The outlines of the parts nobody reaches are drawn at half opacity, line by line. Where two of them meet, as at the west and east stubs of the storage chamber, the overlap is twice as dark and shows as a spot. Right is one even pale tone, for instance with the opacity set on the group. Also in: H-11, at the lone hall's west stub (988,1448 and 988,1456)."},
{"role":"decorator","cell":"H-6/b1","box":[977,700,1117,732],"ids":["exit.zone_line:z764"],"severity":"low","category":"design","title":"Grid line y 704 cuts the tall letters of Adoulin",
"text":"At the exit at 944,748 the tops of d, l and i in the second line of Western Adoulin reach about 3 px above the grid line y 704 (N-05). At the exit at 1712,1260 the same wrapping stays clear of its line. Moving the label down by about 4 px (offset y -52) frees the letters and still leaves about 5 px to the arrow's head."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 258/0 Rala Waterways

All 136 cells were looked at. No finding of medium or worse is for a role; one low one is for the decorator, the rest is for the editors (compose, data).

## Unsure of

- **More than the game map.** The map draws all halls in the data, the game map only some of them. I took this as right, since every floor people can walk on is to show (F-02). No feedback says whether the editors want the halls the game map leaves out.
- **The east frame.** Halls run on past it, about 2 % of the reached floor. Raised for `data`; only the editors can choose another frame.
- **Water in halls the game map leaves out.** The data flags only small parts of the channels as water. I accepted the fill, because the game map colours the same channels green wherever it draws them.
- **Drawbridges.** The doors tool reports "no line" at 27 of them. The way runs on between its two edges, so I took them as open. The three other doors it reports lie east of the frame, and the arena's stub is closed at its end as in the data.
- **Eastern Adoulin at the north-east exit** stands on the grid line y 576. I raised nothing: its letters are clear of all walls, and there is no other gap near the exit.
- **Crossings at 1784,620 and 1784,1004.** The lower way has no faint line under the upper one. The bridge is only 8 px wide, and compose left the lines out; it still reads as a bridge.
""")
