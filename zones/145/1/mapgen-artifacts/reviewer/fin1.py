import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-11']="unchanged, way between the camps open"
d['summary']="The map is ready. The four sunken channels are water now, with light shores, and the bridge lies on top; both changes of the ticket are still in place. Nothing new came up and no finding is open."
d['new']=[]; d['remarks']={}
d['changes']=[{"id":"F006","status":"fixed","why":"All four channels have the pond colour from cave wall to cave wall, with no floor or bare gap left, at (849,1280), (820,575), (820,830) and (1012,830). Their banks follow the texture, the shores are light so that no way looks shut, and the bridge floor lies on top. The two strips of floor behind the water are islands only for the reach check; reachable.geojson has them as reached."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
a=r.index('## Routes'); r=r[a:]
r="""# Review r1 of map 145/1 (Giddeus)

The 27 cells of this review were looked at. No finding is open, and nothing new came up.

- **F006 is fixed.** The four sunken channels, one under the stone bridge and three in the north camps, are filled with the pond colour from wall to wall, with light shores. The bridge lies on top.
- **The ticket's two changes** (tunnel-hollow-ledges, hollows-with-water) are still in place, as checked in r0.

"""+r
def sub(o,n):
    global r
    assert r.count(o)==1,o
    r=r.replace(o,n)
sub("Open all the way; the channels in the camps raised.","Walked again in r1. Open; the way west out of the north-west camp crosses the channel, and its light shores do not look like walls.")
sub("H-6, H-7, I-7. Open;","H-6, H-7, I-7. Walked again in r1. Open, east of the channel in the camp;")
sub("E-11, E-12. Open; the dead end","E-11, E-12. Walked again in r1. Open, and the bridge now has water to cross; the dead end")
sub("only the six huts and blocks that are closed on purpose.","only the six huts and blocks that are closed on purpose, and the two strips of floor behind the channels at F-6 and H-6, which the reachable floor has.")
sub("The finding asks for water with light shores, which fits if they can. If they cannot, the shores must be walls, and the west strip in F-5 is then cut off from its camp.","The light shores fit if they can. If they cannot, the shores must be walls, the way west out of the camp in F-5 is shut, and the strips in F-6 and H-6 are out of reach.")
open('out/report.md','w').write(r)
