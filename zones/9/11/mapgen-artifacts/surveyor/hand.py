import json
p='out/handoff.json'; h=json.load(open(p)); by={x['id']:x for x in h}
C='cartographer';D='decorator';R='reviewer'
by['north-rooms-scope']['text']="Following remark north-rooms-only, the picture and the wall lines hold only the two north rooms and their corridors up to the warps. The label Beaucedine Glacier stays off the map."
for k in ('trimmed-away','loop-end-cut'): by[k]['text']=by[k]['text'].replace('note north-rooms-only','remark north-rooms-only').replace('the note','the remark')
by['corridor-ends-open']['text']="Three corridors end at a warp, a passage to another map of this zone, and are open there, with no wall across: south at (248, 232), east at (284, 216) and east at (284, 232). The straight end of the floor in the picture is the cut of the trim, not an edge in the place. The two east ends fall in the middle of a pair of pilasters, so half a pilaster shows there, and the traced lines bend inward at their ends: draw the sides straight on."
def add(id,box,f,t): h.append({"id":id,"for":f,"applies_to":{"box":box},"text":t})
add('way-past-the-warps',[244.8,212.8,292,240],[C,R],"The style guide now lets the way run on a short, faint piece past a passage, at least 32 px (8 map units). The pictures hold no floor there, so here are the measured sides, in map units. South: u 244.8 to 251.2, from v 232 to 240. East, upper: v 212.8 to 219.2, from u 284 to 292. East, lower: v 228.8 to 235.2, from u 284 to 292. All three run straight that far; past it the hall and the bend of the loop begin, so go no further. Remark north-rooms-only says everything past the warp goes, and ranks first. I read it as the hall, arms and rooms it names, not this fading piece, but that is a reading: the cartographer decides, the reviewer checks.")
add('south-corridor-lines',[244,222,252,232],[C],"The traced lines of the south corridor stop short: at v 230.5 on both sides, and the west side starts at v 223.2. The floor's sides are straight, u 244.8 and u 251.2, from v 223.1 to the warp at v 232.")
add('laid-floor-no-pits',[241,209,285,239],[C,D,R],"All floor is laid stone at one height (-0.2 to 0.1 yalm). The data shows no hole, pit, drop, stairs or water on this part of the map, so there is no ledge or height tone to draw. The two north rooms are walked through on the way to the corridors.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Survey of 9/11, Pso'Xja, regeneration run, r0

## Trims

One trim, `tower-floor`, not changed in this run: the two north rooms and their corridors up to the warps, all at height 0.

- `cut` 3 yalms over the floor: ceilings and upper walls.
- `notfloor` from 3.5 to 20 yalms: cornices and mouldings on the walls, with no way up.
- Three boxes past the warps, each with a `scenery` (takes its floor out of the count and the wall lines) and a `cut` (takes it out of the picture).

Checked again: the cover passes, 100% of the trim's target and of the floor that counts. The four places under "Floor no picture shows" are the hall with its arms and south room, the far end of the loop, and mouldings: all left out on purpose. Wall lines preview: 11 lines, no crossings or loose ends, the three corridors open.

## The regeneration ticket

The style guide of today asks for no change to the trim. What it means for the later roles is in `handoff.json`:

- `way-past-the-warps`: the measured sides of the corridors for 32 px past each warp, for the short faint piece the style guide now draws there.
- `south-corridor-lines`: where the traced lines stop short.
- `laid-floor-no-pits`: laid stone at one height, with no holes, pits, drops or stairs.

## Remarks

- `north-rooms-only`: followed. The round hall, its arms and the south room are out. The wings and the glacier passage are not in the 3D data of this map. The corridors to (1136, 864) and (1136, 928) px stay.

## Findings

None were open.

## Unsure

- Whether `north-rooms-only` ("everything past it goes") also rules out the faint 32 px past each warp. I read it as the hall, arms and rooms it names. The trim holds no floor there either way.
- The far end of the north-east loop, east of both warps to map 16, is cut as well. The remark does not name this piece. To bring it back, remove the `scenery` and the `cut` with box [284, 212, 300, 237].
- The corridors end at the warp positions the brief gives. How deep each warp's trigger reaches is not in the data here.
""")
