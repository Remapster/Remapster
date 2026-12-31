import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right in its ways, outlines, landmarks and names, and all remarks of this run are followed. The name Hall of Transferrence now has a leader to its platform, so it is clear which island it belongs to. Nothing is open."
d['remarks']={}; d['new']=[]
d['changes']=[{"id":"F007","status":"fixed","why":"A short straight leader joins the end of the name to the platform, its dot at 832,704 with clear floor round it. It crosses only the outline of the northwest island. The name can no longer be read as that of the west island's bay. This is no duplicate of F005: that one was about the name being absent, which was fixed, and this one about what the name belongs to."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))
r=open('out/report.md').read(); r=r[r.index('## Routes'):]
r=r.replace("Its name is there since r1, but can be read as that of the west island's bay: raised.","Its name has a leader to the platform since r2. Clear.")
r=r.replace("the name goes, and the finding on it too.","the name and its leader go.")
r="""# Review r2, Promyvion - Mea (20/0), regeneration ticket #762

The 16 cells of this review were looked at; no other drawn cell has changed since r1. F007 is fixed: the name Hall of Transferrence has a short leader to its platform. There are no new findings, and nothing is open. All eight changed remarks of this run are followed.

F007 is not marked as a duplicate of F005: F005 was about a name that was absent, F007 about a name that could belong to two islands.

"""+r
open('out/report.md','w').write(r)
