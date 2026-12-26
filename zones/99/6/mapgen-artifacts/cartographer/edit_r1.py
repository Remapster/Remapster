import json
p='out/drawing.svg';t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
sub('L1113,910 L1108,918"','L1113,910 L1108,918 L1105,928"')
sub('L1125,915 L1122,922"','L1125,915 L1122,922 L1111,937"')
sub('d="M1102,988 L1103,984','d="M1102,987 L1103,984')
sub('L1103,984 L1102,988 L1098,996 L1098,1008','L1103,984 L1102,987 L1098,997 L1098,1008')
sub('<path id="wall-3" ','<path id="wall-11" data-layer="walls-hidden" class="rm-s-water_edge" d="M1102,987 L1098,997"/>\n<path id="wall-3" ')
open(p,'w').write(t)
json.dump([
{"id":"F001","reply":"fixed","text":"Both dashed sides now run on past the bulge and end on the gallery's edge, wall-tf3baf at (1105, 928) and wall-5 at (1111, 937). The bulge and the way itself are unchanged.","changed":["wall-tf3baf","wall-5"]},
{"id":"F002","reply":"fixed","text":"wall-1 now ends on the bridge's edge at (1102, 987); wall-2 already ended at (1098, 997). A new dashed line, wall-11, joins them under the bridge. The garden floor's edge follows the same points.","changed":["wall-1","wall-11","floor-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
open('out/report.md','w').write(r+'''
## Round r1

- **F001**, fixed: both dashed sides of the low way north now reach the garden's edge, as at the way west.
- **F002**, fixed: the shore ends on the bridge's two edges, and a short dashed line joins it underneath.
''')
