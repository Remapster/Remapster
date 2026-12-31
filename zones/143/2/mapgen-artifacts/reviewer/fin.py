import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the game map and the data, and all three new remarks are in: both arms are closed at the boulders in J-7, the north half of the gallery is pale behind its two fences, and one red arrow shows the drop beside the mill. No finding is left for the roles that made the drawing. What remains are low faults in tone and fade, all for compose."
d['remarks']={
"cartographer:boulders-j7-closed":"followed: wall-30 closes the north arm at y 833 and wall-31 the south arm at y 844, no floor between, and the way round by 1277,800 is open",
"cartographer:gallery-north-unreached":"followed: wall-33 and wall-34 stand along the two fences at full strength, and the arcs of wall-12 and wall-15 north of them are pale; the inner edge south of the fences and the tunnel keep their strength",
"decorator:mill-drop-arrow":"followed: one red arrow, size 0.3, from the gallery to the lower floor north of the mill; its middle is about 2 px off the named spot to stay clear of the mill, which the remark's 'about' allows"}
d['coverage'].update({
"H-7":"the small chamber, the climb to the gallery and the loop's tunnels are clean; the heap of rubble at 989,928 is a low mound that the walkable data runs over, so it has no line",
"I-7":"both fence lines, the pale north half and the one red arrow are there as the remarks ask; mill and water in place; the three door points are 0.1 yalm boxes at the mill, no openings; the drop of 14.5 yalm at 1116,878 is the mill's own side; the tone of the north half and the passage's seam are for compose",
"I-8":"the west chamber is closed and clean; the channel's water ends at y 970 in a straight edge, for compose; the two wall ends there are the channel's sides and stay open; no floor lies at the lift",
"J-8":"the side chamber and both round chambers follow the data; the heap of rubble at 1287,986 is a low mound that the walkable data runs over, so it has no line"})
d['new']=[
{"role":"compose","cell":"I-7/b1","box":[1095,825,1146,857],"ids":["floor-5"],"severity":"low","category":"correctness",
"title":"The north half of the gallery has the tone of the low ground",
"text":"North of the two fence lines (wall-33, wall-34) the gallery has the plain tone of the tunnels at about 16 yalm, though the height map has it at about 27 to 31 yalm. The rest of floor-5 is light, also the climbing tunnels, which are light from about 25 yalm on. So the north half reads as low ground beside the lower floor. H-01 asks for a lighter tone on higher floor. In map.svg this part is in tone.L1.b0, the rest of the gallery in tone.L1.b1. A guess at the cause: the tunnel at 16 yalm that runs under the arc is counted in. Right: the north half is as light as the gallery south of the fences, or one shade below it. Also in: I-6."},
{"role":"compose","cell":"I-8/a1","box":[1108,954,1128,972],"ids":["water.mill-channel"],"severity":"low","category":"design",
"title":"The channel's water ends in a straight edge",
"text":"At y 970 the water stops at full strength in a straight edge between wall-18 and wall-21, which taper there. The game map lets the channel run on into the rock and fade. S-05 (2026-12-29) asks for two banks that stop apart, with the water fading out between them. Right: the water fades out over the last stretch, from about y 954 to 970. Also in: I-7."}]
d['changes']=[
{"id":"F002","status":"open","why":"the passage's strip still starts in a straight line at y 896: only its middle goes on in the light tone, and both sides change to the darker one"},
{"id":"F003","status":"fixed","why":"the upright edge at x 1101 and the corner on the east side are gone: the tone now changes along the two fence lines, across the way. That the north half as a whole is too dark is a new finding"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 143/2 (Palborough Mines), run of 2026-12-31

The three new remarks are all followed. Nothing is raised for the cartographer or the decorator. Two new low findings and F002 are for compose; F003 is fixed.

## Routes

- West passage to map 1 (G-6) to the hall and the round chamber (H-6, I-6), then to the east passage to map 1 (I-6, I-7): open all the way, both passages fade out.
- Round chamber (I-6) to the square loop (J-6), by the tunnel at 1277,800 to J-7: open. Both heaps of boulders (1247,776 and 1313,838) read as closed from each side.
- J-7 to the dead-end chambers in the south (J-8, I-8): open, each chamber is closed.
- J-7 up the east climb to the gallery (I-7), past the mill and down the west climb to H-7: open. The fences read as closed. The north half reads as out of reach, but its tone is that of low ground (raised).
- Gallery to the south passage to map 3 (I-7): open, runs under rock; the seam at its start is F002.
- Gallery by the red arrow to the lower floor (I-7), out by the west bank, the loop (H-7, H-8, G-8, G-7) and the small chamber back to the gallery: open.
- Hall (I-6) south by the tunnel under the gallery to the mill chamber: the tunnel reads as going under the arc. It ends at the channel's water.
- Small chamber (H-7) west by G-7 and F-7 to the two dead ends in F-6 and back to the hall by G-6: open.

## What I am unsure of

- **East bank of the channel (I-7).** The data gives no way to it, but the game map colours it as floor. It is drawn at full strength. The cartographer asks the editors whether people can get there; if not, its lines become pale (F-03).
- **Heaps of rubble at 989,928 (H-7) and 1287,986 (J-8).** Each is about 14 px across and 2 to 3 yalm high. The walkable data runs over both, so I took them for low mounds without an outline (W-08). The height map has steps of over 1 yalm on them. If people have to walk round them in the game, each needs a closed outline.
- **Tunnel from the hall to the mill (I-7).** Whether people can cross the channel from its mouth to the lower floor was not tried, as far as the files say.
- **Cause of the dark north half.** That the tunnel below is counted in is a guess; I did not look into compose.
- **Chambers behind the passages to map 1.** The game map draws them here. I followed Z-02 (only a strip on both maps) and raised nothing.
""")
