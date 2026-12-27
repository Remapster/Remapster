import json
def r(f,*ps):
    s=open(f).read()
    for a,b in ps:
        assert a in s,a
        s=s.replace(a,b)
    open(f,'w').write(s)
r('scratch/draw.py',("    p=ring(q.simplify(.8)","    if i=='wall-t6f5a0': continue    # F001: it plugs the mouth of a way\n    p=ring(q.simplify(.8)"))
r('scratch/h.py',("The 29 small","The 28 small"),("as their outlines would be blots.","as their outlines would be blots. So is one larger mound at (843, 1143): its outline made the mouth of the narrow way there look shut (F001)."),
("- 29 steep","- 28 steep"),("round r0\n\nThere were no findings and no feedback.","round r1\n\nF001: fixed. The mound wall-t6f5a0 at the mouth of the western way is gone, and the floor runs on over its place. Nothing else in the drawing changed."),
("- Tree crowns, and mounds under 30 square px.","- Tree crowns, mounds under 30 square px, and the mound of F001."))
json.dump([{"id":"F001","reply":"fixed","text":"Took out the mound wall-t6f5a0 and closed its hole in the floor (floor-1), so the way reads as open. The other 28 mounds and the bank lines are as they were.","changed":["wall-t6f5a0","floor-1"]}],open('out/replies.json','w'),indent=1)
