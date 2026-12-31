import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Both east corridors are closed at the end of their floor now, with clean corners, and nothing else changed. The six channels are still ponds, all doors are open and all floor in each half is reached. No finding is left open."
d["new"]=[]
d["changes"]=[
{"id":"F002","status":"fixed","why":"No open wall end is left: wall-25 and wall-26 close both corridors, and the four walls meet them at full width, as W-10 asks where a line meets another."},
{"id":"F004","status":"fixed","why":"wall-25 at x 1472 and wall-26 at x 1344 close the two corridors from side wall to side wall; the corners join with nothing poking out, and the floor and the openings at doors _0rc and _0rd are unchanged."}]
json.dump(d,open(p,"w"),indent=1)
r=open('out/report.md').read()
def rep(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
s=r.index('# Review r0'); e=r.index('## Routes')
r="""# Review r1 of map 27/3 (regeneration ticket #1390)

The 11 cells of this review were looked at. The two east corridors are closed at the end of their floor (F004, fixed), which settles the square wall ends too (F002, fixed). The remark hollows-with-water is still followed. Nothing new was found, and no finding is open.

"""+r[e:]
rep("K-7, K-6. It looks like a way on; raised.","K-7, K-6. A dead end now, closed by wall-25 (F004).")
rep("K-9, K-10. The same; raised in the same finding.","K-9, K-10. The same, closed by wall-26 (F004).")
rep("The cartographer asks the editor whether to close them. E-01 also says","They are closed on my finding F004. E-01 also says")
rep("The last review called the open ends right. An editor who wants them open can settle it.","The review of 2026-12-27 called the open ends right. If an editor wants them open, wall-25 and wall-26 go.")
rep(" The 4 loose ends are the corridor ends of the new finding.","")
rep("The two at the corridor ends belong to the new finding.","The two at the corridor ends have their wall line now.")
open('out/report.md','w').write(r)
