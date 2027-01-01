import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both wishes of the ticket are on the map: the fishing cave's water is green as a pond in all three parts, and the plank bridge has one straight, even line on both sides with the brown up to it. All routes are open and readable. Only one low blemish is left, for compose, at the faded ends of the two ways in the shaft."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
{"id":"F004","status":"open","why":"Still there at zoom 8: the line of wall-42 runs on faintly for some 12 px along the open end of floor-30, from about (1138, 1150) north-east, and a dark ragged speck of about 2 px stands where each way's end meets the ring, at about (1159, 1143) and (1052, 1090). At zoom 2 the two specks just show. compose makes them; low."},
{"id":"F007","status":"fixed","why":"At zoom 8 both edges of the bridge are one straight line of an even 3 px from y 1104 to 1200, with the brown up to it and nothing on the planks. wall-41 and wall-42 are built lines on the same x as wall-33 and wall-34. That they are built along the rock too is fine: one closed outline has one class, the ticket asks for the even edge, and the curved bends still read as rock."},
{"id":"F008","status":"fixed","why":"water.channel-west, water.channel-middle and water.pool have rm-f-pond and are the pond's green up to their banks, the same in all three. The east end still fades out between its banks, and the plank bridges stay free."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
routes=r[r.index('## Routes'):r.index('## Unsure of')]
tools=r[r.index('## Flagged by the tools'):].rstrip()
new="""# Review r0 of map 26/2, Tavnazian Safehold, regeneration ticket (pond colour, bridge edges)

All 27 cells were looked at. Both wishes of the ticket are on the map. F007 and F008 are fixed. F004 (compose, low) stays open. No new finding.

## The ticket

- **Fishing cave (F-9, G-9):** channel-west, channel-middle and pool have the pond's fill. The fade at the east end is still there.
- **Plank bridge (H-9, I-9):** one straight built line of 3 px on both sides, with the brown up to it. wall-41 and wall-42 are built lines now, also along the rock, where their bends are curves.
- **ramp-drop-arrow (Bev, earlier run):** still followed. The arrow crosses the ramp's edge at about (1048, 1168), its head over the pit.

"""+routes+"""## Unsure of

- **Pit or hole.** Bev's try in the game says that people fall off the ramp into the shaft and do not get back up. By W-11 that would make the west side a hole, with the lighter fill. The remark ramp-drop-arrow says the pit stays as it is, and feedback goes before the style guide, so I raise nothing. An editor may want to settle it, also for the east side (handoff bridge-pit-or-hole).
- **Built line along rock.** W-01 asks for a natural line beside rock. The pit's outline is built all the way round, because one closed outline has one class. I accept it, as it is what makes the bridge's edge even.
- **Pond that runs into a tunnel.** The pool's east end fades out like a river's. The ticket allows either reading; the brief and the game map's green speak for a pond.
- **West tunnel of the fishing cave.** Still drawn dry, though the game map gives it a faint green; the data has dry floor there.
- **Map 26/3.** Whether it shows the same drop with an arrow was not checked, as its drawing is not in this folder.

"""+tools+"""
- Unseen walls of stops.geojson near the ramp to 26/3 (1031 to 1045, 1177 to 1196) and the stairs to 26/1 (1119 to 1143, 1182 to 1201): they stand at about 36 yalms, on the rock rim 14 yalms above the ring, and close neither way.
"""
open('out/report.md','w').write(new)
