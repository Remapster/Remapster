els={}
def add(g,e): els.setdefault(g,[]).append(e)
import re
s=open('drawing.svg').read()
W={m[0]:m[1] for m in re.findall(r'id="([^"]+)"[^>]* d="([^"]+)"',s)}
def P(i): return re.findall(r'-?\d+(?:\.\d+)?,-?\d+(?:\.\d+)?',W[i])
R=lambda i:P(i)[::-1]
def path(p): 
    q=[a for k,a in enumerate(p) if k==0 or a!=p[k-1]]
    return 'M'+' L'.join(q)+' Z'
north=['1150,728','1172,690','1130,650','1020,636','910,650','876,690','900,728']
west=['640,1238','590,1252','550,1224','544,1170','570,1126','625,1116']
import sys
V=sys.argv[1] if len(sys.argv)>1 else 'G'
if V=='A':
    north=['1150,744','1190,700','1150,650','1024,630','900,650','860,700','900,744']; west=['662,1290','600,1290','550,1240','540,1180','550,1120','600,1076','662,1076']
if V=='B':
    north=['1120,764','1150,730','1140,680','1090,650','1024,640','960,650','910,680','900,730','930,766']; west=['648,1240','600,1246','566,1220','556,1180','566,1140','600,1114','650,1122']
if V=='C':
    north=['1096,664','1024,650','956,664']; west=['590,1216','580,1181','590,1146']
EN=['662,1152','656,1142','648,1137','642,1130']; ES=['662,1210','652,1214','645,1222','640,1232']
if V=='G':
    NE=['1092,744','1101,738','1112,736','1122,726','1132,722']; NW=['960,744','950,737','940,735','931,725','920,721']
    north=NE[1:]+['1140,690','1112,664','1070,650','1024,646','978,650','936,664','910,690']+NW[:0:-1]; west=EN[1:]+['606,1124','590,1150','584,1181','590,1212','606,1238']+ES[:0:-1]
    add('coast','<path id="coast.west-channel" class="rm-s-decoration" data-layer="water" d="M'+' L'.join(EN)+' M'+' L'.join(ES)+'"/>')
    add('coast','<path id="coast.north-mouth" class="rm-s-decoration" data-layer="water" d="M'+' L'.join(NW)+' M'+' L'.join(NE)+'"/>')
W58=P('wall-58'); W54=R('wall-54'); W55=P('wall-55')
if V=='R0':
    north=['1096,728','1084,712','1050,702','1010,706','975,700','956,716']; west=['648,1148','634,1158','626,1176','632,1198','646,1212'][::-1]
if V in 'DE':
    W58=W58[:W58.index('1108,790' if V=='D' else '1114,810')+1]
    W54=W54[W54.index('970,806' if V=='D' else '950,812'):]
    W54=W54[:W54.index('683,1128' if V=='D' else '687,1112')+1]
    W55=W55[W55.index('682,1252' if V=='D' else '696,1265'):]
    north=['1140,776','1150,730','1130,690','1080,660','1024,652','970,660','920,690','904,730','920,780']
    west=['640,1262','600,1240','574,1210','566,1181','574,1150','600,1122','640,1104']
main=W55+R('wall-49')+P('wall-56')+P('wall-47')+['1002,943']+P('wall-48')+P('wall-57')+P('wall-50')+W58+north+W54+west
south=P('wall-59')[::-1]+P('wall-60')
holes=[path(P('wall-%d'%i)) for i in range(61,70)]
add('coast',f'<path id="water.sea" class="rm-f-water" fill-rule="evenodd" data-layer="water" d="{path(main)} {" ".join(holes)}"/>')
add('coast',f'<path id="water.south-strait" class="rm-f-water" fill-rule="evenodd" data-layer="water" d="{path(south)} {path(P("wall-70"))}"/>')
ST={'mountain':(60,78,120,80),'hill':(18,32,36,34),'palm':(24,50,48,52)}
def st(g,i,k,x,y,f=1,m=0,layer='decorations'):
    ax,ay,w,h=[round(v*f,1) for v in ST[k]]
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    add(g,f'<use id="{i}" href="#rm-{k}" data-layer="{layer}" x="{x-ax:g}" y="{y-ay:g}" width="{w:g}" height="{h:g}"{t}/>')
st('inner-clearing','mountain.north','mountain',989,1118,1.1,0,'landmarks')
st('inner-clearing','mountain.north-east','mountain',1107,1120,.9,1,'landmarks')
st('inner-clearing','mountain.north-foot','hill',1084,1150,1.05,0,'landmarks')
st('inner-clearing','mountain.south','mountain',983,1223,.9,0,'landmarks')
palms=[(884,1024,.95,0),(944,1000,.95,1),(848,1062,1,0),(853,1106,.9,1),(880,1188,.9,0),
 (1116,1000,.95,0),(1166,1028,1.05,1),(1192,1010,.92,0),(1128,1180,.95,0),
 (1190,1246,1,1),(1212,1282,1.05,0),(1192,1298,.95,0),(870,1322,.9,1),(1166,1318,.95,1),(1212,1330,1,0)]
for n,(x,y,f,m) in enumerate(palms,1): st('coast',f'palm.{n}','palm',x,y,f,m)
add('jetty','<path id="jetty.steps" class="rm-s-stair" data-layer="stairs" d="M986,943 L1001,943 M986,947 L1001,947"/>')
b=open('decor.svg').read()
b=re.sub(r'<g id="south-islet".*?</g>\n','',b,flags=re.S)
b=re.sub(r'(<g id="[^"]*" data-name[^>]*>\n).*?(</g>)',r'\1\2',b,flags=re.S)
for g,e in els.items():
    b=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(e)+'\n',b)
open('out/decor.svg','w').write(b)
