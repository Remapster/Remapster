import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The two channels south of the middle platform are now dry ground with their thin side lines, and the fire bowls stand in them. The map has the look of today's style guide, and its ways, rooms and levels are right. Only two low findings for compose are left: the one-way arrow's border over the lines of the north corridor, and two ledges with square ends.",
"remarks":{},
"coverage":{
"H-4":"unchanged; the passage to map 2 fades, the arrow's border still pales its walls (F008)",
"G-5":"unchanged; arena wall, long ramp and buttresses join",
"H-5":"unchanged; terrace over the dashed passage right, door _479 lies under it, ledge-4 still paled (F008)",
"G-6":"unchanged; west bridge and south wall right, ledge-tb7ff7 still ends square (F009)",
"H-6":"channels are ground now, no water, no patch or seam; the islands reach lists there are only the low channel sides, which people step over",
"G-7":"unchanged; north-west room clean, lever _m75 needs no opening",
"H-7":"unchanged; trap room over the dashed lower corridor clear, lever _m74 needs no opening"},
"new":[],
"changes":[
{"id":"F006","status":"fixed","why":"both water shapes are gone, and the six fire bowls stand on the ground"},
{"id":"F007","status":"fixed","why":"floor-3 runs on through both channels in one even tone, the four thin side lines are kept, and no hole or pit is marked"},
{"id":"F008","status":"open","why":"not the same point as F003: that one was about missing fading sides, which are there now. This one is about the arrow's light border, which still pales wall-9, wall-10 and ledge-4"},
{"id":"F009","status":"open","why":"ledge-tb7ff7 at (925,722) and ledge-t8f785 at (1059,722) still end square; compose has not changed them"}]},
open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 151/4

- The channels south of the middle platform are dry ground now, as asked. Nothing is left that sends the map back.
- I am not certain that the 3D view would draw a water surface if there were one. The heights are the stronger reason: the data's water lies at the height of the channels' own bottom.
- The channels keep a thin line along each side, though they are only 0.6 yalm deep. W-05 gives none to so low a step, W-08 gives one to a sunken channel.
- F008 and F009 are for compose. F008 is not a duplicate of F003: the fading sides are there, but the one-way arrow's light border pales them and the ledge. The arrow is larger than the corridor it stands in.
- The arena, trap room and north corridor are not on the game map. I judged them by the data and the 3D view only.
- The earlier map had the name "Trap Floor". It is gone on purpose: neither the game map nor a remark names it (R-07).
""")
