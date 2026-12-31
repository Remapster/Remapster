import json,os
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"H-8":"both arrowheads are gone; east side of the hall and corridor mouth open, walls join","I-8":"unchanged, corridor bend and door _pm5 open","H-9":"unchanged, the root's outline wall-13 stands as root-outline asks","I-9":"unchanged, way east to 275/8 open and fading"})
d["summary"]="Both findings of the last review are fixed: the red arrows in the great hall and the outline of the low platform are gone, and nothing else moved. Every way is open, every wall joins, and the root is drawn as the remarks ask. No new findings."
d["new"]=[]; d["remarks"]={}
d["changes"]=[
{"id":"F006","status":"fixed","why":"drop-north and drop-south are gone with nothing in their place; the ledge lines and walls of both terraces stand whole, and the ramp between the pillars reads as open floor"},
{"id":"F007","status":"fixed","why":"platform-top is gone and the west hall is plain floor. It is no duplicate of F001: that one was about the paper fill and dark outline that looked like a block, and it allowed this thin line; F007 rests on W-05 as decided on 2026-12-30, after F001 was closed. F001 stays fixed"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read() if os.path.exists('out/report.md') else open('scratch/fin.py').read().split('"""')[1]
a=s.index('## Routes')
s="""# Review r1 of 275/4, regeneration ticket

F006 and F007 are fixed. No new findings, nothing is open.

- **F006:** the red arrows in the great hall are gone; the ledge lines stay.
- **F007:** the outline of the low platform in the west hall is gone. It is not a duplicate of F001, which was about the platform's fill and dark outline and allowed the thin line. F007 rests on a rule decided after F001 was closed.
- The three changed remarks are still followed: the root in H-9 is the closed outline wall-13 with bare paper inside.

"""+s[a:]
s=s.replace("The arrows beside it suggest that there is no way back up; raised.","With the arrows gone (F006), nothing says that there is no way back up.")
s=s.replace("the diamond in the west hall explains nothing to a player; raised.","the west hall is plain floor (F007).")
open('out/report.md','w').write(s)
