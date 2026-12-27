import re
p='out/decor.svg'; s=open(p).read()
tok=open('style/tokens.css').read()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+tok.strip()+'\n'+m[2],s,flags=re.S)
def v(x,a,b,i):return f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="M{x},{a} L{x},{b}"/>'
def h(y,a,b,i):return f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="M{a},{y} L{b},{y}"/>'
hall=[]
for k,x in enumerate((949,953,957,961,965,969),1):
    hall+= [v(x,1055,1080,f'stair-west-{k}'), v(2048-x,1055,1080,f'stair-east-{k}')]
for k,y in enumerate((1036,1031,1026,1021,1016),1):
    hall+= [h(y,904,926,f'stair-northwest-{k}'), h(y,1122,1144,f'stair-northeast-{k}')]
plat=[v(x,1149,1155,f'stair-platform-{k}') if x<846 else v(x,1147,1157,f'stair-platform-{k}') for k,x in enumerate((840,844,849,853),1)]
stones=[('slab','1200,1144 1207,1143 1219,1151 1213,1156'),('slab-2','1214,1159 1224,1149 1228,1152 1219,1161'),
 ('block','1192,1147 1199,1149 1196,1161 1189,1159'),('column','1202,1155 1208,1154 1210,1161 1204,1161'),('stone','1180,1161 1181,1157 1185,1157 1185,1161')]
rub=[f'<polygon id="rubble-{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" points="{q}"/>' for i,q in stones]
def fill(g,items):
    global s
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(items)+'\n'+m[2],s,flags=re.S); assert n==1
fill('great-hall',hall);fill('southwest-warp-room',plat);fill('southeast-corridor',rub)
open(p,'w').write(s)
