import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The ways between the levels are open now: all eight footbridges and all four ramps, and reach lists no island. The covered way's end is clear of the bank and the rocks are gone. Only two small blemishes at the west exit are left."
d['new']=[
{"role":"cartographer","cell":"E-6/b2","box":[606,764,611,773],"ids":["floor-1"],"severity":"low","category":"correctness","title":"A sliver of floor sticks out past the rim at the zone line",
"text":"floor-1 runs along x 608 from y 766 to 962, but the rim walls meet the zone line at about y 771 and 957. So a strip about 1 px wide and 5 px long shows outside the wall at the north end, and a fainter one at the south end; lint names the north one. It was there in the last review too. Right: floor-1 starts and ends at x 608 where the walls and the floor past the exit (floor-11, floor-12) do. Also in: E-7."},
{"role":"compose","cell":"E-7/a2","box":[600,845,616,890],"ids":["floor-1","floor-13"],"severity":"low","category":"readability","title":"A faint seam crosses the sunken way at the zone line",
"text":"At x 608 the tone of the sunken way changes in a straight upright edge, where floor-1 meets the floor past the exit, floor-13. E-02 asks for the floor to go on without a seam. It shows only close up. Right: the way past the exit has the tone of the way before it and then fades."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"Seen close up at all eight footbridges: the banks stop at the bridge's edge lines and both ends are open; reach lists no island."},
{"id":"F002","status":"fixed","why":"All four ramps have a gap in the bank about 8 px wide at the right place, with nothing across."},
{"id":"F003","status":"fixed","why":"The end turns south-east, keeps clear of wall-38 and fades about 10 px before wall-37."},
{"id":"F004","status":"fixed","why":"The four rocks are gone and the floor there is plain."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of map 92/1, Beadeaux [S]

All four findings of r0 are fixed. Two new low ones, both at the west exit: a sliver of floor about 1 px wide outside the rim (cartographer), and a faint seam in the sunken way at the zone line (compose). Both were there in r0 and I missed them.

## Unsure

- The high and the low ground differ only a little in tone. I raised nothing; an editor may want more contrast.
- The game map tints the sunken ways green. There is no water in the data, so the map leaves it out.
- lint lists the two dashed ends of the north-east covered way as loose. They are meant: the way fades out there.
- The seam may come from the height tone or from the fade; I did not look for the cause.
""")
