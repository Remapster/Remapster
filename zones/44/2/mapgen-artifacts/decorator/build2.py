# r2: water and decor of 44/2 from the coast of drawing.svg
import re,sys
CL=sys.argv[1] if len(sys.argv)>1 else 'rm-s-building'
els={}
def add(g,e): els.setdefault(g,[]).append(e)
s=open('drawing.svg').read()
W={m[0]:m[1] for m in re.findall(r'id="([^"]+)"[^>]* d="([^"]+)"',s)}
P=lambda i: re.findall(r'-?\d+(?:\.\d+)?,-?\d+(?:\.\d+)?',W[i])
R=lambda i:P(i)[::-1]
def path(p):
    return 'M'+' L'.join(a for k,a in enumerate(p) if k==0 or a!=p[k-1])+' Z'
NW=['960,745','954,743','949,741','944,738','940,735']; NE=['1087,745','1093,743','1098,741','1103,738','1107,735']
WN=['648,1154','646,1148','644,1143','641,1139','638,1135']; WS=['647,1207','644,1212','642,1217','640,1222','638,1227']
line=lambda a,b:'M'+' L'.join(a)+' M'+' L'.join(b)
north=NE[1:]+['1140,718','1140,690','1112,664','1070,650','1024,646','978,650','936,664','910,690','910,718']+NW[:0:-1]
west=WN[1:]+['606,1124','590,1150','584,1181','590,1212','606,1238']+WS[:0:-1]
main=P('wall-55')+R('wall-49')+P('wall-56')+P('wall-47')+['1002,943']+P('wall-48')+P('wall-57')+P('wall-50')+P('wall-58')+north+P('wall-54')+west
holes=[path(P('wall-%d'%i)) for i in range(61,69)]
add('coast',f'<path id="water.sea" class="rm-f-water" fill-rule="evenodd" data-layer="water" d="{path(main)} {" ".join(holes)}"/>')
add('coast',f'<path id="water.south-strait" class="rm-f-water" data-layer="water" d="{path(R("wall-59")+P("wall-60"))}"/>')
def trim(q,k0,k1):
    # shorten a line at both ends, so that round caps do not overlap
    q=[tuple(map(float,x.split(','))) for x in q]
    def m(u,v,k):
        d=((v[0]-u[0])**2+(v[1]-u[1])**2)**.5; return (u[0]+(v[0]-u[0])*k/d,u[1]+(v[1]-u[1])*k/d)
    q[0],q[-1]=m(q[0],q[1],k0),m(q[-1],q[-2],k1)
    return ['%.1f,%.1f'%x for x in q]
for k,c,i,j,k0,k1 in (('','building',0,2,0,1.2),('.2','water_edge',1,3,1,1),('.3','slope',2,5,1,0)):
    for n,a,b in (('west-channel',WN,WS),('north-mouth',NW,NE)):
        add('coast',f'<path id="coast.{n}{k}" class="rm-s-{c}" data-layer="decorations" d="{line(trim(a[i:j],k0,k1),trim(b[i:j],k0,k1))}"/>')
ST={'mountain':(60,78,120,80),'hill':(18,32,36,34),'palm':(24,50,48,52)}
def st(g,i,k,x,y,f=1,m=0,layer='decorations'):
    ax,ay,w,h=[round(v*f,1) for v in ST[k]]
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    add(g,f'<use id="{i}" href="#rm-{k}" data-layer="{layer}" x="{x-ax:g}" y="{y-ay:g}" width="{w:g}" height="{h:g}"{t}/>')
st('inner-clearing','mountain.north','mountain',1014,1118,1.1,0,'landmarks')
st('inner-clearing','mountain.north-east','hill',1097,1112,1.1,0,'landmarks')
st('inner-clearing','mountain.east','hill',1135,1115,1.1,1,'landmarks')
st('inner-clearing','mountain.north-foot','hill',1086,1150,1.05,0,'landmarks')
st('inner-clearing','mountain.south','mountain',983,1223,.9,0,'landmarks')
palms={1:(910,1001,.92,0),2:(948,999,.95,1),3:(800,1047,.9,0),4:(848,1100,.92,1),5:(880,1188,.9,0),
 6:(842,1050,.95,1),7:(1168,1016,.95,1),8:(1214,1014,.92,0),9:(1136,1172,.92,0),10:(1180,1250,.9,1),
 11:(1212,1272,.95,0),12:(1238,1305,.9,1),13:(872,1316,.95,0),14:(1160,1315,.92,1),15:(1200,1340,1,0),
 16:(1180,1056,.9,0),17:(832,1302,.9,1),18:(864,1364,.95,1)}
for n,(x,y,f,m) in palms.items(): st('coast',f'palm.{n}','palm',x,y,f,m)
add('jetty','<path id="jetty.steps" class="rm-s-stair" data-layer="stairs" d="M986,943 L1001,943 M986,947 L1001,947"/>')
b=open('decor.svg').read()
b=re.sub(r'(<g id="[^"]*" data-name[^>]*>\n).*?(</g>)',r'\1\2',b,flags=re.S)
for g,e in els.items(): b=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(e)+'\n',b)
open('out/decor.svg','w').write(b)
