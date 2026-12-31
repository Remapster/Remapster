import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='door-2k5-edge']
for e in h:
    if e['id']=='no-decor-on-purpose':
        e['id']='little-decor-on-purpose'
        e['text']="Outside Qulun Dome the map has no decor and no label on purpose. The original has no labels there but its exits, the game map prints no name and no landmark, there is no water, and this map has no exit. The passages to 92/1 get no name or arrow. The original's burnt-hole, burnt-hole-rim and one-way-to-147-1 are not brought over: the brief lists them as not carried over because this map has no exit there, and the hole of the game map lies where the dome now is."
    if e['id']=='small-changes-decor':
        e['text']="Table rows 2 to 5 (gone ground, new lamps and small ornaments) change nothing in the decor. In an earlier run mg view showed the lamps and ornaments of row 3 in the M-6 chamber as thin posts, too small to draw; rows 2, 4 and 5 go by the cartographer's note."
    if e['id']=='new-ways-no-stairs':
        e['text']="The tunnel down to door _2k6 is a slope without lines across it in the texture, so a ramp and plain floor (F-08). The chamber between doors _2k4 and _2k5 and the two ways into the dome are level."
    if e['id']=='no-arrows-l8-m8':
        e['text']=e['text'].replace("Those exits are gone in this zone (brief, rows 6 and 7)","Those exits are gone in this zone (brief, rows 7 and 8)")
h+=[{"id":"dome-name-beside","for":["reviewer"],"applies_to":{"box":[1530,886,1664,960]},
"text":"Qulun Dome (remark name-the-dome) is a place name in the next smaller type, region, on two lines beside the dome with a leader, no arrow and no link. The dome is 66 px wide inside its walls; the name in the place type is 94 px wide on two lines and 182 px on one, and finds no clear spot between the walls and grid lines near it. The leader is there because the chamber at (1632, 864) lies as near to the name as the dome does."},
{"id":"dome-platform","for":["reviewer","cartographer"],"applies_to":{"box":[1529,867,1543,878]},
"text":"The only landmark drawn in the dome is the stone platform at its north side (dome-dais), under the banner with the red sign: the texture, the height map and mg view all show it. It has the thin decoration line, not the building line, because the darker line read as a doorway at this size. Left out: the three pillars (about 4 px), the two plank fences, the boxes, and the star of flat stones, which lies on the floor. No data shows water there."}]
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 92/15, regeneration run, round r0

Qulun Dome at L-7 has its name and one landmark. Nothing else on the map changed.

- **name-the-dome, done:** "Qulun Dome" stands to the right of the dome on two lines, with a leader into its middle. It has no arrow and no link. The dome is too small for the name, so it stands beside it, in the type one size smaller than a place's.
- **Landmark in the dome:** the stone platform at the north side, below the banner, as a small eight-sided shape. The texture, the heights and the 3D view show it. The data shows no water, so there is none.
- **Left out in the dome:** the pillars, the plank fences, the boxes and the flat stones on the floor. They are too small, or people walk over them.
- **Rest of the map:** no decor and no labels, as before. The game map prints none there, and this map has no exit. The original's burnt hole and its arrows stay out.
- **Checks:** see the handoff for what is meant. `labels`, `leaders`, `decor-check` and `reach` are clean. I looked at the preview of the whole drawn area.

## Unsure

- Whether the platform helps at this size. It is about 12 px wide; `dome-dais` can go without touching anything else.
- Whether doors _2k4, _2k5 and _2k6 open from both sides. No data here says so. If one opens from one side only, a red bar and arrow belong there (E-09).
- Whether people can come down into the west tunnels from 92/1. The brief says no path reaches them; they stay, as the game map shows them.
""")
