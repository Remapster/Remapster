import re,subprocess,shutil,math
# (area, axis of climb, from, to, side a, side b)
F=[('northwest','x',420,445,474,486),('northwest','x',453,503,474,486),('northwest','x',514,520,474,486),('northwest','y',486,509,410,422),('northwest','y',578,603,410,422),
('northwest','x',422,445,602,614),('northwest','y',548,573,474,486),('northwest','x',486,509,538,550),
('west','y',1154,1178,218,230),('west','x',231,253,1178,1190),('west','x',260,311,1178,1190),('west','x',322,328,1178,1190),
('southwest','y',1062,1085,730,742),('southwest','y',1092,1143,730,742),('southwest','y',1154,1160,730,742),('southwest','x',743,768,1050,1062),
('main','x',969,1019,922,934),('main','x',1026,1050,922,934),('main','y',898,921,1050,1062),
('main','y',1090,1114,1306,1318),('main','x',1254,1277,1114,1126),('main','x',1282,1306,1114,1126),('main','y',1126,1152,1242,1254),
('main','x',1666,1690,858,870),('main','y',870,893,1690,1702),('main','x',1730,1754,922,934),
('main','y',841,891,1754,1766),('main','y',898,921,1754,1766),
('linked-chambers','x',1545,1595,1306,1318),('linked-chambers','x',1666,1672,1306,1318),('linked-chambers','x',1720,1726,1306,1318),
('linked-chambers','y',1282,1288,1690,1702),('linked-chambers','y',1335,1341,1690,1702)]
A=[('southwest',815,1180,-57),('main',1295,864,-115),('main',1440,911,-27),('main',1248,1265,155),('main',1424,1503,-114)]
s=open('decor.svg').read(); G={}
for i,(g,ax,a,b,p,q) in enumerate(F,1):
    st=5 if b-a>8 else 4; n=max(2,(b-a)//st); o=round((a+b-(n-1)*st)/2)
    ts=[o+st*k for k in range(n)]
    d=''.join(f'M{t} {p}V{q}' if ax=='x' else f'M{p} {t}H{q}' for t in ts)
    G.setdefault(g,[]).append(f'<path id="stairs-{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
for i,(g,x,y,r) in enumerate(A,1):
    G[g].append(f'<use id="one-way-{i}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({r} {x} {y})"/>')
for g,l in G.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)
