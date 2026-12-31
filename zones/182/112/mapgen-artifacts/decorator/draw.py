import re
p='out/decor.svg'; s=open(p).read()
def path(id,seg): return f'<path id="{id}" class="rm-s-stair" data-layer="stairs" d="{seg}"/>\n'
def hor(id,x0,x1,a,b): return path(id,' '.join(f'M{x0},{y} L{x1},{y}' for y in range(a,b+1,5)))
def st(id,name,x,y,w,h,ax,ay,k):
    r=lambda v:round(v*k)
    return f'<use id="{id}" href="#rm-{name}" data-layer="decorations" x="{x-r(ax)}" y="{y-r(ay)}" width="{r(w)}" height="{r(h)}"/>\n'
def ver(id,l): return path(id,' '.join(f'M{x},{a} L{x},{b}' for x,a,b in l))
G={
'north-stairs':hor('north-flight-1',1203,1229,632,745)+hor('north-flight-2',1203,1229,760,872),
'south-stairs':hor('south-flight-1',691,717,1272,1385)+hor('south-flight-2',691,717,1399,1512),
'court':'<path id="water.basin" class="rm-f-pond" data-layer="water" d="M806,1099 L858,1099 L869,1110 L869,1162 L858,1173 L806,1173 L795,1162 L795,1110 Z"/>\n'
 +'<path id="fountain" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M821,1125 L843,1125 L850,1131 L850,1133 L840,1133 L840,1139 L850,1139 L850,1141 L843,1147 L821,1147 L814,1141 L814,1139 L824,1139 L824,1133 L814,1133 L814,1131 Z"/>\n'
 +ver('west-stub-steps',[(846,931,950)]+[(x,931,957) for x in range(851,890,5)])
 +ver('east-stub-steps',[(x,1315,1341) for x in range(1032,1069,5)]+[(1072,1319,1341)])
 +st('tree-1','tree',1010,1063,44,52,22,50,.92)+st('tree-2','tree',1096,1074,44,52,22,50,1)
 +st('bush-a','bush-3',840,1302,32,25,16,23,.92)+st('tree-3','tree',873,1306,44,52,22,50,1.07)
 +st('bush-b','bush-3',898,1334,32,25,16,23,.94)+st('tree-4','tree',931,1335,44,52,22,50,.95),
'last-platform':ver('south-stub-steps',[(777,1699,1725),(782,1699,1725),(787,1705,1725),(792,1712,1725)]),
}
for g,b in G.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)(.*?)(</g>)',lambda m:m[1]+b+m[3],s,flags=re.S); assert n==1
open(p,'w').write(s)
