import math,re
def fan(cx,start,end,step,name):
    o=[];a=start+step/2*(1 if end>start else -1);i=1;s=step if end>start else -step
    while (a<end) if s>0 else (a>end):
        c,n=math.cos(math.radians(a)),math.sin(math.radians(a))
        o.append(f'<line id="{name}-{i}" class="rm-s-stair" data-layer="stairs" x1="{cx+21*c:.1f}" y1="{1216+21*n:.1f}" x2="{cx+55*c:.1f}" y2="{1216+55*n:.1f}"/>');a+=s;i+=1
    return o
west=fan(832,270,540,7.5,'stair-west')
east=fan(1216,270,-90,7.5,'stair-east')
warp=[]
for i,s in enumerate((1.5,5.5,9.5,13.5),1):
    dx=dy=s*.7071
    warp.append(f'<line id="stair-warp-{i}" class="rm-s-stair" data-layer="stairs" x1="{824.9+dx:.1f}" y1="{817.1+dy:.1f}" x2="{817.1+dx:.1f}" y2="{824.9+dy:.1f}"/>')
water=['<path id="water-alcove" class="rm-f-water" data-layer="water" d="M1137,1112 L1130,1110 L1118,1112 L1112,1122 L1113,1132 L1118,1133 L1142,1153 L1145,1173 L1158,1173 L1173,1158 L1173,1145 L1153,1142 L1133,1118 Z"/>']
pts=[(353,778,576),(57,706,634),(55,681,678),(55,640,702),(60,582,774),(353,582,1254),(60,640,1326),(55,681,1350),(55,706,1394),(57,778,1452),(353,1258,1452),(57,1330,1394),(55,1355,1350),(55,1396,1326),(60,1454,1254),(353,1454,774),(60,1396,702),(55,1355,678),(55,1330,634),(57,1258,576)]
tower='<path id="tower-outline" data-unreached="1" class="rm-s-detail" data-layer="decorations" d="M1258,576 '+' '.join(f'A{r},{r} 0 0 0 {x},{y}' for r,x,y in pts)+' Z"/>'
lift='<circle id="lift-platform" class="rm-s-detail" data-layer="landmarks" cx="1024" cy="1024" r="13"/>'
g={'great-hall':[tower,lift],'alcove':water,'north-west-hall':warp,'west-ramp':west,'east-ramp':east}
s=open('out/decor.svg').read()
for k,v in g.items():
    s,n=re.subn(rf'(<g id="{k}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(v)+'\n'+m[2],s,flags=re.S);assert n==1
open('out/decor.svg','w').write(s)
