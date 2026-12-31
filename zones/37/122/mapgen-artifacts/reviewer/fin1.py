import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five piers round each teleporter shaft are drawn now, on the gaps the height map shows and alike in both halls. The four parts of floor behind them have paler lines and read as out of reach. Nothing else changed, and nothing new is wrong."
d['changes']=[{"id":"F001","status":"fixed","why":"All five piers stand in both halls, 10 px wide, from the outer wall to the shaft's edge, without floor between their lines; they lie on the gaps of height:halls and line up with the ring's arms. The cut-off parts are paler by F-03, and the handoff west-teleporter-reach says why."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r.replace("# Review r0, map","# Review r1, map").replace("All 49 cells looked at. One finding (medium, cartographer): the piers round both teleporter shafts are missing.","r0 looked at all 49 cells and raised F001, the missing piers round both teleporter shafts. r1 looked at the 15 cells near the change: F001 is fixed, nothing new. The routes by the teleporter halls were walked again, the others are those of r0.")
r=r.replace("looks open all round, but five piers cut it. Raised.","the way ends at the first pier on both sides, and the pale parts behind read as out of reach. F001 fixed.")
r=r.replace("clear to the ring; the same five piers are missing.","clear to the ring; the same piers and pale parts as in the east. F001 fixed.")
r=r.replace("by the shaft's floor.\n","by the shaft's floor. If they do, those lines should be full (F-03). For the editors.\n")
open('out/report.md','w').write(r)
