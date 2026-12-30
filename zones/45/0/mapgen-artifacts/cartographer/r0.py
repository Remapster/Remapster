import json
p='out/drawing.svg'; s=open(p).read()
g='<g id="crag-of-mea" data-name="Crag of Mea">\n<path id="wall-18" data-layer="walls" class="rm-s-wall" d="M1167,591 L1167,639"/>\n</g>\n'
assert s.count(g)==1
open(p,'w').write(s.replace(g,''))
steps="Low rock steps, 2 to 3 yalm high and about 20 px long, cross x 1156 to 1176 from east to west near y 590 and y 626, with open ground between and round them. The same rock stands in some 35 places all over the map. None has a line, in keeping with the approved original and the game map."
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='crag-gone': e['text']+=" The crystal chain that the original has north of it, at (1167, 591) to (1167, 639), is not in this zone either: its wall, wall-18, is out, and crystal-ridge-1 in the decoration goes too (F002)."
h.append({"id":"rock-steps","for":["decorator","reviewer"],"text":steps,"applies_to":{"box":[1125,580,1215,635]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"wall-18 is out, with its group crag-of-mea, which was then empty. The floor is plain there; ledge-18 stays. No ridge or wall runs along that line. One correction: the ground is not quite bare. "+steps+" I left them so; say if you want lines for them.","changed":["wall-18"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, map 45/0, round r0 (regeneration ticket)

One finding was open, and no remarks. The rest of the drawing is unchanged.

- **F001, fixed.** Took out `wall-18`, the wall under the original's crystal chain, and its group `crag-of-mea`, now empty. The chain is not in this zone. The two hillock arches, `ledge-18` and `ledge-19`, stay.
- **Not carried over from the original:** `floor-1` keeps this map's shape, without the crag's holes, as the crag is gone here. The drawn floor matches the walkable floor but for thin slivers along the edges.

## Unsure of

- """+steps+""" Under the style guide's W-05 such a drop could have a ledge. That would be a choice for the whole map, so I drew none.
- The bulge the game map draws west of the north bay, near (786, 538): the data has rock there, so it stays out, as before.
""")
