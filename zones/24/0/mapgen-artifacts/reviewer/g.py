import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has both changes of the ticket, the high-hills and Tavnazia's banner, and Rafeloux River stands beside its river. The vortex's name Valkurm Dunes now stands once, beside its place. All ways, exits, coast and water are right; nothing is open."
d['changes']=[{"id":"F002","status":"fixed","why":"Valkurm Dunes stands once, beside the vortex at x 1469 to 1562, as teleport.swirling_vortex:103; the name on the sea, its leader and its dot are gone, and coast and water are whole there"}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; r=open(p).read()
def sub(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
sub(r[:r.index('What the ticket asked for:')],'''# Review r1 for regeneration ticket #208, Lufaise Meadows (24/0)

F002 is fixed: Valkurm Dunes stands once, beside the vortex, and the name on the sea is gone with its leader. All 14 cells of this review looked at, nothing new found, nothing left open.

The notes below are from r0 and still hold, brought up to date where F002 changed them.

''')
sub("Its name stands there twice; raised.","Its name stands beside it, once (F002, fixed).")
i=r.index("- **The id**"); j=r.index("- **Fewer hills**"); r=r[:i]+r[j:]
open(p,'w').write(r)
