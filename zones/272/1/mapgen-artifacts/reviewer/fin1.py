import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now follows W-07: the clefts round the three western halls and in the two tunnels are gone, and the walls run on smoothly with the floor along them. The line between the two waters under the fall is drawn too. Every way, hall, pool and exit is there and easy to follow; nothing is left open."
d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"wall-110 runs from ledge-1 along the foot of the rock to the corner of wall-t6fb2e.3 and joins at both ends; the pool and the gully are two waters that meet on it, as on the game map."},
{"id":"F004","status":"fixed","why":"Every cleft named is gone, in the halls and in both tunnels, and the notch at (741,1132) too. The floor follows the new walls, the tunnel mouths are open and the west pool is as it was."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
def s(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
i=r.index('## Routes')
r="""# Review r1 of Dho Gates, 272/1 (regeneration ticket #853)

The 29 cells of this round looked at. No new finding. F003 (line under the fall) and F004 (clefts, rule W-07) are fixed, and nothing is open. The change to floor-12 at K-4 is still in the drawing.

"""+r[i:]
s(' Raised: the cleft at G-7.',' The cleft at G-7 is gone (F004).')
s(' Raised: the cleft at H-7.',' The cleft at H-7 is gone (F004).')
s(' F003 is still open here.',' The pool and the gully beside it are now parted by a line (F003).')
s(' Raised: the clefts round the halls.',' The clefts round the halls are gone (F004).')
s('; F003 follows the line of the game map there','; wall-110 follows the line of the game map there')
s('## Routes\n','## Routes\n\nWalked again in r1: those by the western halls, G-7, H-7 and H-9. The other lines are from r0.\n')
open('out/report.md','w').write(r)
