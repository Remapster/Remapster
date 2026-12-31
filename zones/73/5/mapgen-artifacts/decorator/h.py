import json
p='out/handoff.json';d=json.load(open(p))
e=[x for x in d if x['id']=='teleporters-drawn'][0]
e['text']="The three teleporter platforms are the stencil teleporter-aht-urhgan, upright, 20 by 20 px, as the remark platform-stencil asks. That is a little under the stencil's own 24 px on purpose: the remark goes before L-06, and 20 px is the platform's size in the texture. The game map draws none of them, and their blue disc is not water. The grid lines at x 960 and x 1088 run over two of them; compose draws those."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
open('out/report.md','w').write("""# Report, map 73/5, round r0

- platform-stencil, done: the three teleporter platforms are the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, with their middles at (1024, 1024), (1088, 896) and (960, 1152). The six old shapes are out. The new ids are `platform-central`, `platform-northeast` and `platform-southwest`.

As before:

- Stairs: two flights, five treads each, 12 px long.
- Water: none; the blue discs are teleporters.
- Labels: none. The game map prints only the title, and there are no exits with a name to place.

Unsure:

- Size: L-06 wants a stencil in its own size, here 24 px; the remark asks for about 20 px. I followed the remark, and 20 px fits the platform in the texture.
- The grid lines at x 960 and x 1088 run through the middle of two platforms. They are compose's, and the positions are the true ones, so I left it.
""")
