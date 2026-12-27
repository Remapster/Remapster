s=open('scratch/mk.py').read()
new='''
pl=[([219.2,184.8,231.6,187.4],-1.6,-1.3,"north of G-6"),([312.8,248.4,315.7,260.8],-17.6,-17.2,"west of J-8"),([280.8,280.4,283.7,292.8],-17.6,-17.2,"west of I-9"),
([324.3,283,325.6,293.2],-18.1,-17.8,"east of the J-9 pool"),([318,292.1,325.6,293.2],-18.1,-17.8,"south of the J-9 pool"),
([356.3,283,357.6,293.2],-18.1,-17.8,"east of the K-9 pool"),([350,292.1,357.6,293.2],-18.1,-17.8,"south of the K-9 pool"),
([347,250.4,357,251.5],-18.1,-17.8,"north of the K-8 pool"),([355.9,250.4,357,258],-18.1,-17.8,"east of the K-8 pool"),
([218.8,222,219.9,229.6],-2.1,-1.8,"west of the G-7 pool"),([218.8,228.5,229,229.6],-2.1,-1.8,"south of the G-7 pool"),
([250.8,318,251.9,325.6],-10.1,-9.8,"west of the H-10 pool"),([250.8,324.5,261,325.6],-10.1,-9.8,"south of the H-10 pool"),
([231.4,284,240,285.6],-1.6,-1.3,"north of the tunnel in G-9"),([271.8,195.8,281.8,197.2],-1.6,-1.3,"south of I-6"),
([295.2,188,296.4,195.4],-1.6,-1.3,"east of the I-6 pool"),([263.8,184.8,270.8,186.6],-1.6,-1.1,"north of H-6"),([263.6,196.8,270.6,198.2],-1.6,-1.3,"south of H-6")]
for b,l,h,w in pl: ops.append({"op":"notfloor","box":b,"h":[l,h],"why":"flat collision plate that runs on behind the rock wall, no room to stand: "+w})
# far slabs of rock top the cut leaves, too far from any tunnel floor
json.dump('''
s=s.replace('\njson.dump(',new,1); open('scratch/mk.py','w').write(s)
