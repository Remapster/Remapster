import subprocess
def add(area,xml): print(subprocess.run(['./mgpy','svgq.py','add',area,xml],capture_output=True,text=True))
# tower outline: game map, one corner mirrored about its centre
cx,cy=1013,1016
q=[(437,-239),(445,-285),(420,-314),(381,-312),(371,-330),(355,-337),(337,-339),(337,-355),(330,-371),(312,-381),(314,-420),(285,-445),(239,-437),(205,-480),(110,-532),(0,-532)]
# east point up to north point, then each quarter turned
seg=[(532,-110),(480,-205)]+q
d=f'M{cx+532},{cy}'
pts=seg
for k in range(4):
    r=[]
    for x,y in seg:
        for _ in range(k): x,y=y,-x
        r.append(f'{cx+x},{cy+y}')
    for i in range(0,len(r),3): d+=' C'+' '.join(r[i:i+3])
add('hall',f'<path id="tower-outline" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="{d} Z"/>')
def st(area,i,d): add(area,f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>')
for area,n,a,b,v in [('southwest-room','sw',(827,1211),(837,1221),(-1,1)),('southeast-room','se',(1221,1211),(1211,1221),(1,1)),('northeast-room','ne',(1221,837),(1211,827),(1,-1))]:
    for k,o in enumerate((0,3,7,10)):
        st(area,f'stair-{n}-{k+1}',f'M{a[0]+o*v[0]},{a[1]+o*v[1]} L{b[0]+o*v[0]},{b[1]+o*v[1]}')
# south flight: treads bowed toward the hall. (left, right, end y, crown y)
T=[(1004,1044,1167,1156),(1008,1040,1169,1161),(1012,1036,1171,1166),(1014,1034,1174,1171)]
T+=[(1007,1041,y+4,y) for y in range(1176,1213,5)]
for k,(l,r,e,c) in enumerate(T):
    st('south-passage' if k>2 else 'hall',f'stair-south-{k+1}',f'M{l},{e} Q1024,{2*c-e} {r},{e}')
