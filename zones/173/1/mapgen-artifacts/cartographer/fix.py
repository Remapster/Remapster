s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("'<path id=\"context-%d\" data-layer","'<path id=\"floor-%d\" data-layer"); r("%(n+1,F,d(P(s),True)) for n,(_,s)","%(n+4,F,d(P(s),True)) for n,(_,s)")
r("w('shore-%d'%(n+1),s,True,","w('wall-%d'%(n+3),s,n!=1,")
r('"340,1257 327,1236 327,1198 334,1183 352','"334,1183 352')
r("('ledge-1','cavern',","('ledge-4','cavern',\"340,1257 327,1236 327,1198 334,1183\"),\n('ledge-5','cavern',\"818,1054 825,1069 825,1108 818,1121\"),\n('ledge-6','cavern',\"848,1053 838,1070 838,1106 848,1118\"),\n('ledge-7','cavern',\"866,1040 848,1053\"),\n('ledge-1','cavern',")
r('802,1053 818,1054 825,1069 825,1108 818,1121")','802,1053 818,1054")')
r('"866,1040 848,1053 838,1070 838,1106 848,1118 862','"848,1118 862')
r('"688,1298 692,1297 702,1306 718,1307 724,1314 717,1325 704,1319 690,1325 688,1314 690,1307"','"686,1314 690,1307 688,1298 692,1297 702,1306 718,1307 727,1316"')
r("[ISLE,PITS]+POOLS)","[ISLE,PITS,POOLS[0],POOLS[2]])")
r("floor=d(","""a,b=ring.index((727,1316)),ring.index((686,1314)); assert b-a==4
ring[a+1:b]=P(POOLS[1])[1:-1][::-1]
floor=d(""")
open('scratch/build.py','w').write(s)
