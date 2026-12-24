s=open('scratch/build.py').read()
s=s.replace("925,1075 912,1074","924,1077 912,1075").replace("1182,1030 1203,1029","1182,1030 1197,1032 1210,1029")
a=s.index(' W("wall-te0278"');b=s.index('("round-chamber"')
s=s[:a]+''' W("wall-te0278",J(wA,wN,wB,rN,tW[:7])),W("wall-1",shore,"rm-s-water_edge"),W("wall-taba06",J(eA,rS,tE[:7]))]),
'''+s[b:]
s=s.replace(',W("wall-4",rN),W("wall-5",rS)','').replace('W("wall-td25a0",tW),W("wall-t72966",tE)','W("wall-td25a0",tW[6:]),W("wall-t72966",tE[6:])')
s=s.replace("r=lambda","J=lambda *l:[q for i,x in enumerate(l) for q in (x if i==0 else x[1:])]\nr=lambda")
open('scratch/build.py','w').write(s)
