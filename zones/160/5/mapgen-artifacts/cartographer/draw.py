# Builds the area groups of out/drawing.svg. Walls share points with the floor.
import re
P=lambda pts:"M"+" L".join(f"{x},{y}" for x,y in pts)
# west tunnel, exit (y 896) to the gate (x 912)
ne=[(851,896),(851,906),(853,918),(862,930),(869,936),(879,941),(898,942),(901,954),(912,953)]
sw=[(815,896),(815,906),(818,917),(823,927),(835,941),(837,948),(850,957),(865,964),(885,975),(899,978),(901,967),(912,967)]
# gate to chamber, north and east side, down to the ledge's east end
n=[(912,953),(923,954),(926,943),(940,946),(955,953),(972,964),(987,968),(1000,975),(1012,978),(1021,974),(1031,975),(1054,984),(1069,996),(1074,1006),(1075,1027),(1078,1046),(1081,1057)]
s=[(912,967),(923,967),(924,978),(934,979),(944,983),(958,990),(980,1006),(976,1014),(974,1025),(975,1035),(980,1048),(990,1060),(1003,1067),(1016,1073),(1037,1075),(1053,1080)]
ledge=[(1081,1057),(1074,1065),(1065,1074),(1053,1080)]
te=[(1081,1057),(1084,1063),(1089,1079),(1097,1093),(1104,1129),(1106,1152)]
tw=[(1053,1080),(1060,1090),(1068,1116),(1072,1152)]
ctxN=[(851,896),(851,878),(853,873),(858,865),(831,860),(829,865),(818,882),(815,891),(815,896)]
ctxS=[(1106,1152),(1107,1192),(1073,1192),(1072,1152)]
def floor(i,pts,layer="floor-L0"): return f'<path id="{i}" class="rm-f-floor_field" data-layer="{layer}" d="{P(pts)} Z"/>'
def wall(i,pts): return f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{P(pts)}"/>'
g=lambda i,n,l:f'<g id="{i}" data-name="{n}">\n'+"\n".join(l)+"\n</g>\n"
exitn=floor("floor-1",ctxN,"context").replace("data-layer",'data-covered="no" data-layer')
out=g("west-tunnel","West Tunnel",[exitn,floor("floor-2",ne+sw[::-1]),wall("wall-t5a111",ne),wall("wall-t0d90d",sw)])
out+=g("chamber","Chamber",[floor("floor-3",n+ledge[1:]+s[::-1][1:]),wall("wall-td00f5",n),wall("wall-tda412",s)])
out+=g("south-east-tunnel","South-east Tunnel",[floor("floor-4",ctxS,"context"),floor("floor-5",te+tw[::-1]+ledge[::-1][1:-1]),wall("wall-te72bf.1",te),wall("wall-te72bf.2",tw),wall("ledge-te72bf",ledge)])
t=open("out/drawing.svg").read()
t=t[:t.index("</defs>")+8]+out+"</svg>\n"
open("out/drawing.svg","w").write(t)
