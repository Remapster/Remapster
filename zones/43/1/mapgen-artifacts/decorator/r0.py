import json
p='out/decor.svg';s=open(p).read()
g='<g id="closed-tunnels" data-name="Closed tunnels">\n</g>\n'
assert s.count(g)==1
open(p,'w').write(s.replace(g,''))
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='tunnel-end-drop':
        e['for']=['reviewer']
        e['text']="The hut tunnel ends about 20 yalms over the valley floor, at the cartographer's ledge line (remark tunnel-mouth-ledge-j8). The files do not say whether players can jump down here, and the remark asks for no red arrow, so there is none."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 43/1, round r0 of the regeneration run

No feedback and no findings for the decorator.

## This round
- The floorplan changed in two places: a ledge line at the east mouth of the hut tunnel (tunnel-mouth-ledge-j8), and the tunnels behind the two southern palisades are gone (behind-palisades-out). No decor lay there, so no shape was changed or added.
- The empty group "closed-tunnels" is out of `decor.svg`, as the drawing no longer has it.
- Every point of the river still lies on a point of the drawing's lines.
- All drops in `stops.geojson` are river banks of about 2 yalms with a way back up. They get no red arrow.

## On the map, from the last run
- The river, in one piece from the west end to the north and east ends, under the three crossings.
- The two ponds, at (809,680) and (744,1303), with a thin edge.
- Three rocks: two where the game map draws rings, (907,1275) and (1267,1211), and one more hump from the data at (1155,960).
- Six trees for the wood in the southern valley.

## Left out
- Labels: the game map names nothing on the land, and there are no exits.
- Stairs: the last run found no lines across the climb in the texture, so the slopes are ramps.
- Tents and fires of the camps: small, and not on the game map.

## Unsure
- The trees: the game map draws none; the data has a whole wood there.
- The river's colour runs a few px over the narrow rock bank, most at about (984,1020) and (1020,1122), to end at the drawn line.
- The hut tunnel's end at (1211,1056): whether players can jump down, which would need the one-way arrow.
''')
