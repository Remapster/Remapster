import json
p='out/handoff.json'; h=json.load(open(p))
new=[
{"id":"canal-drops-no-arrow","for":["reviewer"],"applies_to":{"box":[956,512,1030,1152]},
"text":"No red arrow stands at the six ledges by the canal, by the remark canal-bank-ledges: nobody has tried in the game whether people can drop there. The drops that stops.geojson lists all lie along the canal banks, on floor that the data calls out of reach, so they get no arrow either."},
{"id":"chamber-upper-steps-missing","for":["cartographer","reviewer"],"applies_to":{"box":[1044,1048,1196,1196]},
"text":"The cartographer's entry chamber-clutter-left-out points to an entry chamber-upper-steps, which is not in the decorator's brief. The brief lists rock faces of about 1.5 yalm on the west, east and south sides of the great chamber, with floor out of reach behind them, and the drawing has no line there. Please check whether that is meant. The decorator drew nothing over it."},
{"id":"palborough-arrival-no-label","for":["reviewer"],"applies_to":{"box":[978,779,1010,817]},
"text":"People arrive from Palborough Mines at (987, 787) on the water work. The brief marks it as arrival only, the game map prints no name there and exits.json has no label for it, so it has no name and no arrow."}]
ids={e['id'] for e in new}
h=[e for e in h if e['id'] not in ids]+new
open(p,'w').write(json.dumps(h,indent=2)+'\n')
open('out/report.md','w').write('''# Zeruhn Mines, map 172/0, decorator, r0

A run for a regeneration ticket. There were no remarks and no findings for the decorator.

## This run
- The floorplan has six new ledges where the tunnel mouths drop to the canal banks (H-6, H-7), by the cartographer's remark canal-bank-ledges. They stay as they are.
- `decor.svg` and `labels.json` are unchanged. The canal still has every point of its shore lines, the pool still meets its walls, and the checks of decor, labels and leaders report nothing.
- No red arrow at the six ledges: the remark asks for none. The drops in the data all lie along the canal banks, which nobody reaches, so they get none either.
- The handoff has three new entries: canal-drops-no-arrow, chamber-upper-steps-missing and palborough-arrival-no-label.

## On the map, from the earlier runs
- The canal, in the river colour, between its two shore lines, on under the bridge and round the water work. compose fades it at both open ends, as the game map does.
- The pool at the west end of the southwest tunnel, in the pond colour, with a thin edge towards the tunnel.
- The two exit names, the only names the game map prints besides the title. "Korroloka Tunnel" is on one line instead of two, so that it keeps clear of the grid line.

## Left out
- Stairs: the slopes have no treads in the texture, so they are ramps.
- The wheels and beams of the water work, the sheds, crates and rubble of the great chamber, and the shelves in the cells: the game map draws none of them.
- A rock in the closed gap of the small loop (H-10): the gap is only about 8 px high, and the closed ends say enough.

## Unsure
- The great chamber: the brief has rock faces of about 1.5 yalm along three sides, with floor out of reach behind them, and no line is drawn there. The cartographer's note on it, chamber-upper-steps, did not reach the decorator.
- The arrival from Palborough Mines on the water work has no name, as the game map prints none.
- The pool: the game map fills it green, the water data is unsure there.
- The wheels: a possible landmark, but only 6 px wide each. They would crowd the slots.
- The canal and the pool have no name in the files here, so they have no label.
''')
