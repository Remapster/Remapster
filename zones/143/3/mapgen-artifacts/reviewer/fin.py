import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The red one-way arrow of the south way from Waughroon Shrine is on the map, and the red arrow on the river is gone, as the editor asked. Every way is open and the map is easy to follow. Only the blunt ends of the canal's lines are left, a low one for compose."
d['remarks']={"decorator:no-river-arrow":"followed"}
d['coverage']['L-8']+="; the tunnel stub is open because the data is cut there (E-01)"
d['new']=[]
d['changes']=[
 {"id":"F005","status":"open","why":"Unchanged: the four lines at x 640 and the two south ones at x 1536 still end blunt. It is for compose, so for the editors."},
 {"id":"F010","status":"withdrawn","why":"The remark no-river-arrow overrules it: nobody can drop there on foot and only the boat goes there. one-way.zeruhn-boat is out, and no red arrow belongs at the river."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
i=r.index('## Routes')
r="""# Review r0 for the regeneration ticket, 143/3, Palborough Mines

The red one-way arrow the ticket asks for is on the map, in the south tunnel (I-9). The red arrow on the river is gone, as the remark no-river-arrow asks; the name Zeruhn Mines and its leader are still there, and the south arrow stays. F010, which had asked for the river arrow, is withdrawn. F005, the blunt ends of the canal's lines, stays open: low, for compose. No new findings.

I-11 and J-11 are empty on purpose: the game map has only an ink blot there.

"""+r[i:]
sub("The name and its leader show the place, the red arrow that the boat only leaves (F010).","The name and its leader show the place. There is no red arrow, by the remark no-river-arrow.")
a=r.index("- **The boat to Zeruhn Mines.**"); b=r.index("- **The arrow of the south way**"); r=r[:a]+r[b:]
sub("Nobody has tried it in the game.","An editor tried the tunnel in the game and says the arrow is right (2026-12-30).")
sub("An editor set this label by hand, so it is no finding. On the floor at about (1057, 1060) it would be clear.","The remark no-river-arrow says name and leader stay as they are, so it is no finding.")
sub("is open because the data is cut there. E-01 could also be read to close it.","is open because the data is cut there: the 3D view shows nothing beyond. E-01 could also be read to close it.")
open('out/report.md','w').write(r)
