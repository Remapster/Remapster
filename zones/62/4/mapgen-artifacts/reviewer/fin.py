import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The one cave way from Bhaflau Thickets to Mount Zhayolm is drawn whole, open at both ends and true to the data, with both exits named as on the game map. Nothing would lead a player wrong. One blemish for compose: the two long ramps show no height steps."
d['coverage'].update({
 "G-8":"the way runs from the hall to the south-west with whole, smooth walls that follow the data",
 "H-8":"the round hall has its true shape and is open to both ways; the low humps in it are rightly left out; its tone is the same as on the ramps, see the new finding for compose",
 "G-9":"the way fades open to the south a little past the game map's end and holds the marker zone_1; no wall at the south gate, rightly; the arrow starts at the end of the way and points south as on the game map. The drops listed near (865, 1132), (857, 1168) and (872, 1158) are the rough foot of the cave wall along the drawn sides, those from y 1181 down belong to the dead end left out on purpose"})
d['new']=[{"role":"compose","cell":"H-8/b2","box":[854,829,1050,1137],"ids":["tone.L0.b0"],"severity":"low","category":"design",
 "title":"the long ramps have one flat tone instead of going shade by shade",
 "text":"The hall lies at about -20 yalms and both ways climb from it to about +10 at the zone lines and on to about +20, as the height map shows. The finished map lays one single tone, tone.L0.b0, over the whole of floor-1, so the climb cannot be seen. H-02 asks that a long ramp goes from shade to shade along its length: the hall in the plain or darker shade, each way lighter in steps toward its exit. The cartographer reports in the handoff flat-tone that setting the three heights only made the whole area darker, so it looks like compose does not divide this one area. Also in: G-7, H-7, G-8, G-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 62/4 (Halvung)

The map is in order: walls, floor, both exits and their names agree with the data and the game map. One low finding, for compose.

## Unsure

- **Tone of the ramps.** The ways climb about 30 yalms from the hall to the zone lines, but the whole floor has one tone, where H-02 asks for steps. I did not try other heights myself; that they do not help is the cartographer's word (handoff flat-tone). The game map shows no height here either, so the editors may find the even tone fine.
- **Dead ends past the zone lines.** The data's floor goes on west in the north and south in the south. Both are left out, as the game map does not draw them (E-02). I agree with that.
- **Drops.** The tool lists 13 spots with no line. I take them for the rough foot of the cave wall, or for floor in the dead ends that are left out, and raised none.
""")
