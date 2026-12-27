import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and easy to read. The five big rocks added this round are on their places, and every way round them stays free. What is left is one low point for compose: the high floor at the exit hall has no lighter tone."
d['coverage'].update({
"J-8":"unchanged, bend clean",
"K-9":"walls unchanged and whole; the climbing corridor still has one tone, now raised for compose",
"K-10":"hall and its mouth unchanged and clean; still no lighter tone, now raised for compose",
"K-11":"unchanged, hall fades out past the exit line; same tone as before"})
d['new']=[{"role":"compose","cell":"K-10/c3","box":[1382,1130,1434,1408],"ids":["floor-5","floor-1"],"severity":"low","category":"design",
"title":"The climb to the exit hall gets no lighter step of tone",
"text":"Carries on F001, which the cartographer cannot mend. By H-01 and H-02 higher floor is lighter, and a long ramp goes from shade to shade. The corridor climbs from about -1 yalm at (1278, 1070) to 15 at the hall, and floor-5 lies at about 16. mg tone gives the main floor as -1.13 and one step as 15 yalm, so the hall is more than one step up. Yet the corridor top has the colour of the crossing (#eac883), and floor-5 is plain laid floor (#f1daa4). The low end of the north-west tunnel, about as far below, does get its darker step (#e1bd79). The cartographer tried other heights and reports that the whole corridor always takes one single step, that of its low end, and the hall with it, though floor-5 is a piece of its own. Right: the hall and the top of the corridor one step lighter, with the change on the way up. Also in: K-9, K-11."}]
d['changes']=[
{"id":"F001","status":"withdrawn","why":"The cartographer's refusal is right: with the measured main floor, no height they tried in mg tone lightens the hall, and a false main floor would spoil other places. The tone itself is unchanged, so the point goes on as a new finding for compose."},
{"id":"F002","status":"fixed","why":"wall-4, wall-5, wall-6 and wall-7 are closed natural outlines on the rocks of the texture and height map, with the floor inside open. wall-8 at the crossing is a rock of the same kind, about 3 yalm high, and leaves all four ways free."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, 208/6, Quicksand Caves

All 21 cells of this review looked at. F002 is fixed, F001 is withdrawn, and its point goes on as a new low finding for compose.

What I am unsure of:

- **Height tone.** The hall lies about 17 yalm above the main floor and one step of tone is 15, yet it gets none. I did not repeat the cartographer's trials with other heights; I only checked that the colours and the heights in use are unchanged.
- **Rocks.** I checked the five outlines against the texture and the heights of this map. I have no picture of map 1 here, so whether they look alike on both maps is for the zone review.
- **Root pillars** (H-7, H-10). They have the decorator's thin brown line, while the rock just south of the north one now has a wall line. They are different things, but an editor may want one look for both.
- **Strip west of the sand pit** (E-7) and the **trap floor**: as in my last report. The strip is steep but walkable in the data, and nothing on the map says that people fall through the trap floor.

Lines the tools print and that are no fault: the islands reach lists are the insides of the rocks; the two loose ends are the open ends of the rims; door _5sl is the trap floor over the dashed tunnel.
""")
