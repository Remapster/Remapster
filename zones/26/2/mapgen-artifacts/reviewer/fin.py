import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The red arrow the ticket asks for stands on the ramp's edge west of the shaft, with its tail on the ramp and its head over the pit; pit, ramp and lines are as before. The far ends of the ways to 26/3 and 26/1 now fade softly into the brown. All routes are open and readable; only low blemishes are left."
d['remarks']={"decorator:ramp-drop-arrow":"followed"}
d['coverage']['G-9']="Pool and channel with their two plank bridges, floor on both sides; the water has the river's colour, not the pond's: raised, low"
d['new']=[{"role":"decorator","cell":"G-9/b3","box":[787,1115,934,1190],"ids":["water.channel-west","water.channel-middle","water.pool"],
"severity":"low","category":"design","title":"The fishing cave's water has the river's colour, not the pond's",
"text":"water.channel-west, water.channel-middle and water.pool are filled with rm-f-water. The brief's table \"Hollows with water\" lists all three, at (797, 1152), (829, 1151) and (886, 1152), and says each is a pond; W-12 and S-03 fill such a hollow with rm-f-pond, the greener colour. The game map tints this pool green too. Right: the same three shapes with rm-f-pond in place of rm-f-water, nothing else changed. If the water is meant as a river, because it runs on into the east tunnel, say so in the reply. Also in: F-9."}]
d['changes']=[
{"id":"F004","status":"open","why":"Still there at zoom 8: the line of wall-42 turns at about (1138, 1150) and runs on faintly for some 12 px along the open end of floor-30, and small ragged dark specks stand where each way's end meets the ring, at about (1158, 1141) and (1052, 1090). compose makes them; low."},
{"id":"F006","status":"fixed","why":"The brown now comes in softly over the last stretch of floor-23 and floor-30, with no sharp edge across either end. At zoom 2 both read as ways that lead on into the shaft."},
{"id":"F007","status":"open","why":"The drawing has not changed here: at zoom 8 the edges of the bridge still swell and narrow on the pit side along wall-33 and wall-34. At zoom 2 it hardly shows; low."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
routes=r[r.index('## Routes'):r.index('## Unsure of')]
routes=routes.replace("Their far ends look like platforms over the shaft: raised for compose.","Their far ends fade into the brown now and read as ways that lead on (F006 fixed). The red arrow on the ramp's edge reads as a drop into the shaft.")
tools=r[r.index('## Flagged by the tools'):]
new="""# Review r0 of map 26/2, Tavnazian Safehold, regeneration ticket (ramp arrow)

All 27 cells were looked at. The remark ramp-drop-arrow is followed. F006 is fixed. F004 (compose, low) and F007 (cartographer, low) stay open. One new finding, low, for the decorator: the colour of the water in the fishing cave.

## The ticket

- **ramp-drop-arrow:** one small red one-way arrow across the ramp's edge at (1048, 1168), pointing east, about 23 px long, tail on the ramp and head over the pit. The arrow's shaft crosses the edge at y 1168. The lower wing of the head reaches about y 1173, 2 px past the stretch the remark names, but over the pit; it misleads nobody.
- Pit, ramp and lines are as they were: drawing.svg and labels.json are the files of the last review.

"""+routes+"""## Unsure of

- **Pit or hole.** Bev's try in the game says that people fall off the ramp into the shaft and do not get back up. By W-11 that would make the west side a hole, with the lighter fill. The remark says the pit stays as it is, and feedback goes before the style guide, so I raise nothing. An editor may want to settle it, also for the east side.
- **Colour of the fishing cave's water.** The brief calls the three hollows ponds, so I ask for the pond's colour. The water also runs on into a tunnel, which would speak for a river.
- **Map 26/3.** Whether it shows the same drop with an arrow was not checked, as its drawing is not in this folder.
- **West tunnel of the fishing cave.** Still drawn dry, though the game map gives it a faint green; the data has dry floor there.

"""+tools
open('out/report.md','w').write(new)
