import re,json
p='scratch/widen.py';s=open(p).read()
assert ",'ledge-t589aa']: rm(i)" in s
s=s.replace(",'ledge-t589aa']: rm(i)","]: rm(i)")
s=s.replace("open('out/drawing.svg','w')","""lo60=max(new[60].exterior.coords,key=lambda q:q[1]); hi57=min(new[57].exterior.coords,key=lambda q:(q[1],abs(q[0]-lo60[0]))); print('neck',lo60,hi57)
add('wall-60','<path id="ledge-2" class="rm-s-wall" data-layer="walls" d="%s"/>'%fmt([lo60,hi57],False))
open('out/drawing.svg','w')""")
open(p,'w').write(s)
r=json.load(open('out/replies.json'))
r[0].update(reply='partly',changed=['ledge-1'],text="Drawn as asked: ledge-1 along the drift from (1168, 1074) to (1190, 1078). ledge-t589aa stays. The height map shows a sharp step of 4 to 5 yalms along that drift (10 to 11 yalm on top, about 6 beside it), and barriers.geojson has it as a face nobody crosses, as it has the one under ledge-t03a73. W-05 asks for a line at such a drop, and says the walkable floor does not tell, because it fills narrow steep strips in.")
json.dump(r,open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='crevices':
        a,b=e['text'].split(' The narrowest floor'); e['text']=a+" Between wall-60 and wall-57, at (663, 882), nobody gets through: the ground drops 7 to 8 yalms there, so ledge-2 joins the two."
h.append({"id":"snow-drifts","for":["decorator","reviewer"],"applies_to":{"box":[1048,1030,1194,1082]},"text":"Three short ledges stand alone on the field, ledge-t03a73, ledge-t589aa and ledge-1: snow drifts with steep sides. ledge-t589aa stays although the walkable floor runs across it: the height map has a step of 4 to 5 yalms there."})
json.dump(h,open('out/handoff.json','w'),indent=1)
q=open('out/report.md').read()
def c(a,b):
    global q
    assert a in q,a
    q=q.replace(a,b)
c(" The one exception is wall-60 and wall-57 at (663, 882): 6 px, as before."," Only wall-60 and wall-57 come closer, 6 px as before. Nobody gets through there: the ground drops 7 to 8 yalms and unseen walls stand along it. The line was missing, so ledge-2 now joins the two.")
c("F001 to F004 are fixed; see replies.json.","F002, F003 and F004 are fixed. F001 is done in part: ledge-1 is drawn along the drift that had no line, but ledge-t589aa stays, because the height map shows a step of 4 to 5 yalms there. See replies.json.")
c("## Unsure\n","## Unsure\n- ledge-t589aa: the walkable floor runs across it, the heights and barriers.geojson say nobody crosses. A try in the game would settle it.\n")
open('out/report.md','w').write(q)
