import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='arrows-in-tunnels':
        e['applies_to']={'box':[790,838,1714,1514]}
        e['text']=("Remarks smaller-red-arrows and tunnel-drops-arrows: one-way-1 to one-way-5 have size 0.5 and keep their direction. Each is moved 2 to 6 px forward from the point in the remark, because at half size the wings would else lie on the ledge; now only the tail crosses it. one-way-6 (L-7, pointing east) and one-way-7 (M-8, pointing west) have size 0.3, the smallest allowed. They are 1 px past the point in the remark and turned by 4 degrees to follow the tunnel. Measured on drawing.svg, the red shape of these two keeps only about 0.4 px clear of the edge of the wall lines, as the free floor there is about 7 to 8 px wide and the head 6 px. Their light border comes up to the walls.")
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 195/16, round r0 (regeneration ticket)

- Remark smaller-red-arrows: the five red arrows have half their size (0.5) and keep their direction. Each is moved 2 to 6 px forward from the point in the remark, so that only its tail crosses the ledge and not its wings. The ledge shows on both sides, and the arrows are clear of the walls.
- Remark tunnel-drops-arrows: two new red arrows of size 0.3, one-way-6 in L-7 pointing east and one-way-7 in M-8 pointing west, each across its new ledge in the middle of the tunnel.
- Nothing else of the decor or the labels is changed.

As before:

- Labels: the six exits to Batallia Downs, the only names on the game map, stand where it prints them or close by.
- Stairs: drawn in the sloping built corridors, measured on the heights.
- Water, gold buildings, woods: the game map has none, so none are drawn.

Unsure of:

- The two new arrows keep only about 0.4 px between the red and the wall lines. 0.3 is the smallest size the style guide allows, so they cannot get more room. They are also small on the whole map.
- Coffins and the low platforms in the chambers are left out, as on the game map. They are 3 to 6 px large.
- The small framed squares near some cave ends are not drawn. What they are is not known.
""")
