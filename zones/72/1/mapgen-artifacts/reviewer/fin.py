import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A small ruin, true to the data and the game map: hall, corridors, three chambers and the south arc are all there, with walls that join and doorways that are open. The drop to the south terrace has its line and shadow. Two blemishes: two free pillars on the terrace are not drawn, and the title lacks the game map's line Zhayolm Remnants."
d['coverage'].update({
"H-8":"main hall, north part: walls join, the door at (1024,960) is open, the four pillars stand where the texture has them; the 1.4 to 1.6 yalm drops listed at pillar feet are small posts, no ledges",
"I-8":"east chamber and corridor: walls join, both narrow doorways open; the two free ends in lint at (1147,1021) and (1157,1021) are the sides of the doorway",
"G-9":"no floor here, only paper; the balcony outside the arc is rightly left out",
"H-9":"ledge of 4.5 yalms with its shadow, closed arc, three platforms in place; the terrace's two free pillars are missing",
"I-9":"no floor here, only paper; balcony and dark rock pillar are rightly left out"})
d['new']=[
{"role":"decorator","cell":"H-9/b2","box":[992,1122,1056,1131],"ids":["pillar-nw","pillar-ne","pillar-sw","pillar-se"],"severity":"low","category":"missing",
"title":"The two free pillars on the south terrace are not drawn",
"text":"The four pillars of the main hall are drawn, but the two tall ones that stand free on the south terrace, at (996,1126) and (1052,1126), are not. In 3D they are as tall and as plain to see as those in the hall. Each takes about 6 by 7 px, 11 to 12 square yalms, more than the 9 that W-08 lets go. Right looks like this: one small circle at each spot, radius about 3 px, in the style of pillar-nw, on decorations. Keep the four in the hall as they are. The half pillars in the terrace's side walls, at (972,1120) and (1080,1120), need nothing."},
{"role":"compose","cell":"H-2","box":[964,196,1084,236],"ids":[],"severity":"low","category":"missing",
"title":"The title lacks the line Zhayolm Remnants",
"text":"Under the title the game map prints a second line, ~Zhayolm Remnants~, at about (1022,384). It is the only text that tells which part of the ruins this is. The finished map has Map #1 there and the name nowhere. The decorator's handoff no-names-in-ruins says the same, and is right that it is no label inside the map. For the editors to decide: show Zhayolm Remnants under the title, in place of Map #1 or with it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 72/1, Alzadaal Undersea Ruins

The map is good: no finding is medium or worse. Two are low, one for the decorator and one for compose, which goes to the editors.

## What I am unsure of

- **South terrace.** It lies 4.5 yalms below the hall and no stairs lead down. The data counts it as reached. I could not tell whether people can step over the edge, so I ask for no red arrow (E-09). Somebody who knows the place in the game could say.
- **Tone of the terrace.** It has the same tone as the hall, because mapgen's tone steps are 15 yalms here. The ledge and its shadow show the drop well enough, so I raise nothing.
- **North stair hall.** The game map ends at the door at (1024,960). The data has walkable floor behind it, up to a closed door, so it is right to draw it. I could not check whether players can open the first door.
- **Basins.** The three platforms look like shallow water in the texture. The game map shows no water, so they rightly have no water colour (S-01).
- **Title.** Whether Zhayolm Remnants replaces Map #1 or joins it is for the editors.
""")
