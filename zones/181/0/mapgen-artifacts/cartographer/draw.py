p='out/drawing.svg'; s=open(p).read()
A=889
def m(pts): return [(x,2*A-y) for x,y in pts]
def d(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
cave=[(719,865),(814,865),(826,859),(832,849),(832,842),(871,845)]
slant=[(871,845),(880,838),(925,855),(925,869)]
cor1=[(925,869),(1194,869)]
def pil(x): return [(x,852),(x,861),(x+5,867),(x+14,867),(x+19,861),(x+19,852)]
ch=[(1194,869),(1194,852)]+pil(1240)+pil(1307)+[(1373,852),(1373,869)]
cor2=[(1373,869),(1508,869)]
north=[]
for l in (cave,slant,cor1,ch,cor2): north+= l if not north else l[1:]
floor=north+m(north)[::-1]
W='class="rm-s-wall_built" data-layer="walls"'
def w(i,pts,x=''): return f'<path id="{i}" {W}{x} d="{d(pts)}"/>'
def f(i,pts,l='floor-L0'): return f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}" d="{d(pts,True)}"/>'
U=' data-unreached="1"'
g=[('west-tunnel','West Tunnel',[f('floor-1',[(655,865),(719,865),(719,913),(655,913)],'context'),f('floor-2',floor),w('wall-tce9f9',cave),w('wall-t457a9',m(cave))]),
('first-chamber','First Chamber',[w('wall-tc9d2f',slant),w('wall-t95712',m(slant))]),
('corridor','Corridor',[w('wall-1',cor1),w('wall-2',m(cor1))]),
('second-chamber','Second Chamber',[w('wall-t41c6c',ch),w('wall-3',m(ch))]),
('east-corridor','East Corridor',[w('wall-4',cor2),w('wall-5',m(cor2)),w('wall-t0ceb8',[(1508,869),(1508,909)])]),
('behind-last-gate','Behind the Last Gate',[f('floor-3',[(1508,869),(1619,869),(1619,909),(1508,909)]),w('wall-6',[(1508,869),(1619,869),(1619,909),(1508,909)],U),w('wall-tde991',[(1585,869),(1585,909)],U)])]
b=''.join(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(x)+'\n</g>\n' for i,n,x in g)
open(p,'w').write(s[:s.index('</defs>')+7]+'\n'+b+'</svg>\n')
