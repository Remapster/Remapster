import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the game map closely, on the true positions of the data. The four pits now show their sand as natural ground and stand out from the stands. The only thing left is the missing shadow at the drops, which is for compose."
d['changes']=[
{"id":"F001","status":"fixed","why":"floor-47 to floor-50 show the sand of all four pits in the natural colour. The edges are where the texture has them, the stone border and the ramps stay laid floor, and the walls did not move."},
{"id":"F002","status":"open","why":"The layer shading.gen.drops in map.svg is still empty: no shadow at the gallery's inner edge or in the pits along their rim."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.split('## Unsure',1)[1]
r=r.replace("- lint: 16 loose ends, all fine:","- lint: 16 slivers, new: the 3 px of stone border left between the sand and the walls of the gate ways. They are true to the texture and show as a thin light edge.\n- lint: 16 loose ends, as before, all fine:")
open('out/report.md','w').write("# Review r1, map 71/2 (The Colosseum)\n\nF001 (the pits' sand) is fixed in all four pits. F002 (no shadow at any drop) is still open and is for compose. Nothing new was found; only the floor of the pits changed.\n\n## Unsure"+r)
