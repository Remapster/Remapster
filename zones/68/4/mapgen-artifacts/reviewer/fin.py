import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave is right and easy to read. The five pillars and the mound's upper bank are now drawn, in the right places, and all ways stay open. What is left is for compose: the floor keeps one tone on the long ways down, though the tone heights are set."
d['coverage'].update({
 "I-8":"pillar wall-3 stands on its ring of the height map, with no floor inside and room to walk all round it; the mouth of the south-east tunnel is open",
 "H-9":"pillar wall-5 stands on its ring of the height map, with no floor inside; the south end of the chamber is closed. The drop listed at (1004, 1086) is a root",
 "I-9":"walls and exit unchanged and right; the floor still has one tone all the way down (new finding for compose). The drop listed at (1179, 1114) lies past the exit, and the one at (1118, 1143) is ceiling rock and roots"})
d['new']=[{"role":"compose","cell":"I-9/b2","box":[1092,1096,1142,1148],"ids":["floor-1"],"severity":"low","category":"design",
 "title":"One tone on the long ways down, though the tone heights are set",
 "text":"Takes over from F001. The floor of the south-east tunnel falls from about -9 yalm at (1115, 1095) to -21 at (1104, 1138) and -34 at the exit (1142, 1126). The main floor is now set to -8.8 and the lowest to -37 (used as -38.8), so one step of tone is 7.5 yalm and the exit lies about three steps down. Yet map.svg has a single tone shape, tone.L0.b0, over the whole floor, and the colour is #eac883 at (1120, 1075), (1104, 1140) and (1132, 1130) alike. H-02 has a long ramp in a dungeon go from shade to shade along its length. Right: the tunnel gets darker step by step towards the exit, and the chambers stay plain. The way down to 68/5 falls from about -9 to -22 yalm and has no step either. Also in: I-8, H-8."}]
d['changes']=[
 {"id":"F001","status":"withdrawn","why":"The cartographer did their part: the heights are set, and the finished map still has one tone shape over the whole floor. The fault lies with compose. It is a duplicate of the new finding for compose of this review, 'One tone on the long ways down, though the tone heights are set', which carries its points."},
 {"id":"F002","status":"fixed","why":"ledge-2 follows the upper bank from the wall at (1072, 1059) round the north to where the bank flattens at (1054, 1066), and reads well beside ledge-1."},
 {"id":"F003","status":"fixed","why":"All five pillars are drawn as closed outlines of 8 to 10 px, on the rings of the height map at the places named, with the floor taken out. The thin posts stay out. How they compare with the other maps of the zone I cannot see here."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 68/4, Aydeewa Subterrane, after the zone review

F002 (the mound's upper bank) and F003 (the five pillars) are fixed. F001 is withdrawn and goes on as a new low finding for compose. Nothing is left for the cartographer or the decorator.

What I am unsure of:

- **Tone of the ways down.** The heights are set and the exit lies about three steps below the main floor, yet compose lays one tone over the whole floor. I can see the result but not the cause. It may be meant for natural floor in caves; then the finding can be dropped.
- **The pillars.** They fit the data of this map. I see this map only, so I could not compare them with those of 68/3, 68/5 and 68/7.
- **The mound.** The walkable floor runs over both banks, so people may be able to walk up. The two banks are now at least drawn alike.

The two loose ends that lint lists are the tapered ends of the mound's lines, where the banks run out. The drops listed are roots, low steps, ceiling rock and tunnel past the exits.
""")
