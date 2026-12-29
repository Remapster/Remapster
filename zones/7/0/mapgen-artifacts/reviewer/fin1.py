import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both findings are fixed: the tall rock at the Tor's north-west corner is drawn whole, and the loose stub at the west plain's edge is gone. Nothing else changed for the worse, the ways, exits, names and gas marks are as right as before, and the arrow drop-z074 changed on master is kept."
d['new']=[]
d['changes']=[
{"id":"F010","status":"fixed","why":"The hole of floor-200 takes in the whole rock along the rim the height map shows, x 1260 to 1266, y 1024 to 1031, joined to the Tor's foot. The curl is gone, the cliff line, rock tone and dark ground follow the new edge, and the ground west and north stays open."},
{"id":"F011","status":"fixed","why":"The hill's east side meets the plain's edge in one point at (767,969) and nothing pokes out. The like stub on its west side is gone too. The hill stays joined to the land, and the gas mark's way is as open as before."}]
json.dump(d,open(p,'w'),indent=1)
q='out/report.md'; t=open(q).read()
a,b=t.split('- The checks:',1)
a="""# Review r1, map 7/0 (Attohwa Chasm)

The 21 cells round the changes looked at. F010 (the rock at the Tor's north-west corner) and F011 (the loose stub at (765,971)) are fixed, and there is no new finding. The arrow drop-z074, changed on master, is kept.

"""
b=b.replace("The rock at (1263,1027) is raised.","The rock at (1263,1027), raised in r0, is drawn whole now.")
open(q,'w').write(a+'- The checks:'+b)
print(len(d['coverage']))
