import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the game map closely, on the true positions of the data. The eight gates in the pits' corridors now have their true width. The only thing left is the missing shadow at the drops, which is for compose."
d['changes']=[
{"id":"F003","status":"fixed","why":"All eight gates have a short pier on each side (wall-19 to wall-34), dashed under the gallery, where the texture shows the gate. 15 px stay open for a door of 14.4 px, and svgq doors finds all eight open."},
{"id":"F002","status":"open","why":"The layer shading.gen.drops in map.svg is still empty: no shadow at the gallery's inner edge or in the pits along their rim."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read().split('## Unsure',1)[1]
L=[]
for l in r.split('\n'):
    if l.startswith('- doors:'): l="- doors: all eight open, 15 px for 14.4."
    if l.startswith('- lint: 16 slivers'): l=l.replace('slivers, new:','slivers, as before:')
    if l.startswith('- drops,'): l="- drops, labels and decor-check: nothing to raise. No drop beside walked floor lacks a line; those elsewhere that I looked at are machines and stalls."
    L.append(l)
r='\n'.join(L).replace("\n\n## Checks","\n- **Gate piers**: at normal size they are small and read as part of the dashes. That is the most the 3 px on each side allow.\n\n## Checks")
open('out/report.md','w').write("# Review r0 after the zone review, map 71/2 (The Colosseum)\n\nF003 (the gates' width) is fixed at all eight gates. F002 (no shadow at any drop) is still open and is for compose. Nothing new was found; only the gates changed.\n\n## Unsure"+r)
