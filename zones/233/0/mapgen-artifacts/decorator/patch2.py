s=open("scratch/build.py").read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("(1188,1193,1198,1203,1208)","(1187,1192,1197,1202,1206)")
r('A="audience-chamber"\n','A="audience-chamber"\nfor y in(918,922,1049,1053): stair(C,962,y,971,y)\n')
r("not in exits.json, see handoff south-exit","zone id from the marker in features.geojson; not in exits.json, see handoff south-exit-label")
open("scratch/build.py","w").write(s)
