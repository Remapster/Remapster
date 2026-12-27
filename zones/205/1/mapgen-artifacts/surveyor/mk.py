import json
ops=[{"op":"cut","above":3,"why":"the rock ceiling and the rock mass over the tunnels"}]
top=[([176,176,304,208],3,"north row, tunnels at about 0"),([208,208,272,240],3,"G-7 and H-7, tunnels at about -2"),
([176,240,240,304],3,"west chamber, floor at -4 to -1"),([272,208,304,240],1.5,"I-7, tunnel falls from 0 to -8"),
([240,240,272,304],1.5,"H-8 and H-9, tunnels fall from 0 to -8"),([208,304,240,336],1.5,"G-10, tunnel falls from 0 to -8"),
([304,208,336,240],-6.5,"J-7, tunnel falls from -8 to -16"),([272,240,304,272],-6.5,"I-8, tunnel falls from -8 to -16"),
([272,304,304,336],-6.5,"I-10, tunnel falls from -8 to -16"),([240,304,272,336],-5,"H-10, tunnel at -8"),
([304,240,368,304],-12.5,"east side, tunnels at -16"),([272,272,304,304],-12.5,"I-9, tunnel at -16")]
for b,h,w in top: ops.append({"op":"notfloor","box":b,"h":[h,20],"why":"top of the solid rock, about 12 yalm over the tunnel, nobody gets up there: "+w})
sk=[([272,214,276,240],-8.2,-2.5,"west of I-7"),([272,234,304,245],-16.2,-2.5,"between I-7 and I-8"),([299,240,304,272],-16.2,-7,"east of I-8"),
([240,243,244,272],-8.2,.2,"west of H-8"),([240,266,272,277],-8.2,.2,"between H-8 and H-9"),([268,272,272,304],-8.2,.2,"east of H-9"),
([208,307,212,336],-8.2,.2,"west of G-10"),([208,330,240,336],-8.2,.2,"south of G-10"),
([304,208,336,213],-16.2,-7,"north of J-7"),([331,208,336,240],-16.2,-7,"east of J-7"),
([299,304,304,336],-16.2,-7,"east of I-10"),([272,330,304,336],-16.2,-7,"south of I-10")]
for b,l,h,w in sk: ops.append({"op":"notfloor","box":b,"h":[l,h],"why":"base plate outside the tunnel's rock wall, no way to it: "+w})
pl=[([219.2,184.8,231.6,187.4],-1.6,-1.3,"north of G-6"),([312.8,248.4,315.7,260.8],-17.6,-17.2,"west of J-8"),([280.8,280.4,283.7,292.8],-17.6,-17.2,"west of I-9"),
([324.3,283,325.6,293.2],-18.1,-17.8,"east of the J-9 pool"),([318,292.1,325.6,293.2],-18.1,-17.8,"south of the J-9 pool"),
([356.3,283,357.6,293.2],-18.1,-17.8,"east of the K-9 pool"),([350,292.1,357.6,293.2],-18.1,-17.8,"south of the K-9 pool"),
([347,250.4,357,251.5],-18.1,-17.8,"north of the K-8 pool"),([355.9,250.4,357,258],-18.1,-17.8,"east of the K-8 pool"),
([218.8,222,219.9,229.6],-2.1,-1.8,"west of the G-7 pool"),([218.8,228.5,229,229.6],-2.1,-1.8,"south of the G-7 pool"),
([250.8,318,251.9,325.6],-10.1,-9.8,"west of the H-10 pool"),([250.8,324.5,261,325.6],-10.1,-9.8,"south of the H-10 pool"),
([231.4,284,240,285.6],-1.6,-1.3,"north of the tunnel in G-9"),([271.8,195.8,281.8,197.2],-1.6,-1.3,"south of I-6"),
([295.2,188,296.4,195.4],-1.6,-1.3,"east of the I-6 pool"),([263.8,184.8,270.8,186.6],-1.6,-1.1,"north of H-6"),([263.6,196.8,270.6,198.2],-1.6,-1.3,"south of H-6")]
pl+=[([296,225.6,301.8,227.2],-9,-8.6,"south of the tunnel in I-7"),([264,257.6,269.8,259.2],-9,-8.6,"south of the tunnel in H-8"),([232,321.6,237.8,323.2],-9,-8.6,"south of the tunnel in G-10"),
([321.4,232,323,237.8],-17,-16.6,"east of the tunnel in J-7"),([289.4,264,291,269.8],-17,-16.6,"east of the tunnel in I-8"),([289.4,306.2,291,312.2],-17,-16.6,"east of the tunnel in I-10"),([257.4,296,259,301.8],-9,-8.6,"east of the tunnel in H-9")]
ops[1:1]=[{"op":"cut","h":5,"box":[144,176,304,304],"why":"rock slabs at 12, too far from a tunnel for the first cut"},{"op":"cut","h":-10,"box":[304,240,368,304],"why":"rock slabs at -4 round the eastern tunnels, too far from a tunnel for the first cut"}]
for b,l,h,w in pl: ops.append({"op":"notfloor","box":b,"h":[l,h],"why":"flat collision plate that runs on behind the rock wall, no room to stand: "+w})
# far slabs of rock top the cut leaves, too far from any tunnel floor
json.dump({"format":"remapster-trim/2","trims":[{"name":"tunnels","why":"the one storey of cave tunnels and chambers","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
