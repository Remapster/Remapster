import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The cave reads clearly and has today's looks: natural walls and ground, both exits open and fading with arrow and name, the pond green with a thin edge, no hole or pit to mark. "
 "All ways are open and the walls join. No findings; one doubt, the steep bank at the northeast tunnel mouth, is in the report.")
c=d['coverage']
c['I-5']="tunnel bend open, both natural walls run through; the bank at b4 is a slope inside the drawn floor"
c['I-6']="both bends open, walls join; the banks at b1 and d3 are slopes against the wall, inside the drawn floor, so no line"
c['J-6']="bend to the south open, walls continuous; the bank at c4 is a slope inside the drawn floor, so no line"
c['J-7']=("tunnel mouth at b3 open; the bank there rises 1.5 to 1.9 yalm over about 1.2 to 1.5 yalm of ground, no steeper than the west bank in I-8/c2 that the data has as walked, so no ledge raised; the doubt is in the report")
c['I-8']="tunnel mouth open; the bank at c2 rises 1.7 yalm but the walkable floor runs over it, so no line; walls join at both corners"
c['F-9']="tunnel south open, walls continuous, small bends as on the game map"
c['F-10']="exit to The Boyahda Tree open, the way goes on 53 px and fades; the arrow starts at its end, the name stands clear below it"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, 154/0 Dragon's Aery

No findings. All 15 cells were looked at. The ticket's points are met: natural walls and ground, both exits open with a fading way, arrow and name, the pond green with a thin edge. There is no hole or pit to mark.

Unsure of:

- **Tunnel mouth, J-7/b3, about (1264, 908).** The way is drawn open, but it is no gentle dip. Seen from the tunnel, a steep mossy bank crosses the whole mouth: it rises 1.5 to 1.9 yalm, from -8.4 to about -6.6, over some 1.2 to 1.5 yalm of ground. The walkable floor stops at its top, and starts again farther up the tunnel; the data flags the ground between as water. So the data does not say whether people can walk up here. I raised nothing because the bank where the west tunnel enters the same chamber (I-8/c2) is as high and at least as steep, and there the walkable floor runs over it. If players can only drop down from the chamber into the tunnel, the map needs a ledge and a red arrow here. Someone should try it in the game.
- **Pond, G-7.** The brief's table says the game map shows plain ground there. The game map does show a green, outlined area, so I agree with the green pond.
- **Low shelf in the pond chamber, G-7/d3, about (930, 900).** It rises 1.1 to 1.5 yalm, a little over the climb. It lies against the wall and the game map has no line there, so I raised nothing. A strict reading of W-05 may want one.
- **Drops the check lists.** `finish` reports 21 with no line. Most lie past the two zone lines, where the drawing ends on purpose. The others are banks against a wall. I looked at the larger ones, not at each small one.
""")
