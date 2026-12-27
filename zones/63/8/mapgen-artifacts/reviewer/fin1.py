import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The floor now shows its height: plain in the north and east, lighter step by step to the western end chamber. All eight passages have solid sides that fade, and every way is open. One blemish is left for compose: on the climb over the chasm the tone jumps two shades at once."
d['new']=[{"role":"compose","cell":"G-7/d3","box":[846,916,956,958],"ids":["floor-5"],"severity":"low","category":"design",
"title":"The tone jumps two shades at one edge on the climb over the chasm",
"text":"On the way over the chasm the tone goes from plain to two shades lighter at one hard, slanting edge near (946, 924). The way climbs evenly: about 37 yalm at (970, 919), 43 at (946, 924), 47 at (920, 933), 51 at (905, 941) and 55 at (890, 950). With the points set (main floor 39, 8 yalm a step) the part from about (946, 924) to (905, 941) belongs one shade lighter, and only the part west of it two. H-02 asks for a long ramp that goes from shade to shade. The ledge at (860, 948), 56 yalm high, stays plain beside floor of the same height that is two shades lighter. The cartographer reports that the points cannot mend either; a cause may be that the patches are under 40 square yalms (H-04)."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"Higher floor is lighter now: plain in the north and east, one shade up at 50 yalm, two at 57 to 60, three in the western end chamber at 70. The slopes of the western loop and of both end chambers go from shade to shade. Main floor 39 and highest 71 do this better than the values I gave. The jump left on the climb over the chasm is a finding of its own, for compose."},
{"id":"F002","status":"fixed","why":"All eight passages have solid sides that fade out, also the four at (896, 576), (1024, 576), (1120, 1120) and (1280, 1344)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 63/8, Lebros Cavern

All 34 cells were looked at again. Both findings of r0 are fixed. One new finding, low, for compose: on the climb over the chasm the tone jumps two shades at one edge, and a short ledge beside it stays plain.

## Unsure

- **Cause of the jump.** That the patches are too small for a tone of their own (H-04) is a guess, the cartographer's and mine. I could not test it here.
- **Floor at 50 yalm.** One shade lighter makes natural ground almost the colour of the bare paper (#edd095 and #edd08e). It follows from the tone rule and the walls keep it clear, so I raise nothing. The editors may want to look at the west tunnels.
- **Drops.** The check still lists 111 drops with no line beside walked floor, as in r0; no wall was changed. In r0 I judged only the 17 tallest, by their position. The other 94 are not checked one by one.
""")
