import re,subprocess
s=open('drawing.svg').read()
holes=[]
for i,d in re.findall(r'<path id="(floor-\d+)"[^>]*? d="([^"]+)"',s):
    subs=re.findall(r'M[^M]+',d)
    if len(subs)>1: print(i,subs[1:])
    holes+=[x.strip() for x in subs[1:]]
holes+=["M685,1043 L698,1045 L705,1038 L706,1030 L704,1023 L693,1024 L686,1028 L683,1036 Z",
"M1338,1118 L1355,1119 L1364,1110 L1365,1105 L1362,1097 L1356,1095 L1348,1094 L1339,1098 L1336,1108 Z"]
def add(a,x): print(subprocess.run(['./mgpy','svgq.py','add',a,x],capture_output=True,text=True))
add('plank-ways','<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="M0,0 L2048,0 L2048,2048 L0,2048 Z %s"/>'%' '.join(holes))
F={'north-wreck':{'fore-n':[(986,898,988,904),(990,896,993,902),(995,895,997,901)],
 'fore-s':[(990,908,992,914),(994,906,996,912),(998,905,1000,911)],
 'stern':[(962,920,964,926),(966,919,968,925),(971,918,973,924)]},
 'south-wreck':{'fore-n':[(1014,1182,1018,1188),(1018,1180,1022,1185),(1022,1177,1026,1182)],
 'fore-s':[(1021,1191,1025,1196),(1025,1188,1028,1193),(1028,1185,1032,1190)],
 'stern':[(990,1200,994,1205),(993,1197,997,1202),(997,1195,1001,1200)]}}
for a,fs in F.items():
  for n,ls in fs.items():
    add(a,'<path id="stairs.%s.%s" data-layer="stairs" class="rm-s-stair" d="%s"/>'%(a,n,' '.join('M%d,%d L%d,%d'%l for l in ls)))
