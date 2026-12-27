import json
p='out/decor.svg'; s=open(p).read()
for a,b in [('L1060,1043 L1067,1079 L1059,1081','L1059,1044 L1066,1079 L1059,1081'),('L1043,1084 L1035,1085 Z','L1043,1084 L1036,1085 Z'),('L1058,1081"','L1058,1080"')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['finger-by-position']['text']="Devil's Finger is drawn as the rock pillar at (1254, 1047), with the paper colour inside (L-01). The game map starts its leader at about (1264, 1018), on a tongue of land in the pond that this zone's data does not have. That the pillar is the landmark is a reading: no data names it. F002 asks the editors about it."
d['long-leader-abbey']['text']="The leader of Bellenorgue Abbey crosses three lines besides the river's edges, against N-11: the pit wall-72, and both sides of a way, wall-tf2901 and wall-tff94f.1. The tool also reports it along wall-72 for 16.3 px, where it goes straight across that narrow pit. The label stands where the game map prints it, and the game map's own leader crosses the same ways. labelspot finds no better spot within 420 px."
d['pits']['text']="The gold fills and outlines of the three pits and the thin outline of the fourth are gone from the decor: compose fills all pits (W-11, W-12). So the gold spots of the game map show as brown pits here. That is meant."
d['finger-label-near']['text']="Devil's Finger stands in two lines in the block east of the pond, not where the game map prints it, near (1790, 1066): from there its leader crossed two walls (F003). It is one type smaller now, region, as it is wrapped; at the larger size it stood 0.4 px from wall-t3c099."
h.append({"id":"abbey-porch-steps","for":["reviewer"],"applies_to":{"box":[1034,1034,1048,1044]},"text":"The abbey has five low steps before its north door, about 5 px deep in all. At 4 to 6 px between lines only one line would fit, right beside the building's outline, so they are left out. The flight on the bent bridge at (1083, 1031) is drawn."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 85/1 (La Vaule [S])

## Round r0, for the ticket "bring it to the style guide of today"
No findings or feedback were open for this role.

- Pits: the gold fills and outlines at the three dead ends, and the outline of the fourth pit in the north, are gone. compose fills the pits now (W-11, W-12).
- Devil's Finger: the pillar has the paper colour inside, not rock grey (L-01), and stands just clear of the pond's shore. Its label is one type smaller (region), as it is wrapped, and is clear of the wall again.
- Stairs: the flight on the bent bridge to the abbey is drawn (F-08), three lines.
- River: the water ends at the bank wall-57, as the new floor there asks (F006).
- Abbey: two sides moved in by 1 px, to stand clear of the pits round the mound.
- The classes inside decor.svg are those of today's tokens.css.

Kept: the river, the pond, the abbey's gold shape, and the places of the other four labels and of the exit's arrow.

## Checks
- `labels`: all 5 clear.
- `leaders`: Bellenorgue Abbey is still reported (long-leader-abbey in the handoff).
- `decor-check`: see the end of this file.

## Unsure
- Whether the pillar is Devil's Finger, or the tongue of land of the game map should be drawn (finger-by-position, F002).
- The spelling of The Peehune (peehune-spelling).
- The long leader of Bellenorgue Abbey (long-leader-abbey).
- Whether players can drop from the ledges round the abbey's grounds. Nothing here says so, so there are no red arrows (E-09).
- Maison de Beaulaurand is left to map 85/0 (maison-left-out).
""")
