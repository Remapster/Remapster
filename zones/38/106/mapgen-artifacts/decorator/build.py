"""Writes the groups of out/decor.svg from the lists below."""
import json,re
S=json.load(open('style/stencils.json'))
def use(n,x,y,k=1,id=None,lay='decorations',flip=False):
    s=S[n];w,h=(round(v*k,1) for v in s['size_px']);ax,ay=(v*k for v in s['anchor_px'])
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    return f'<use id="{id}" data-layer="{lay}" href="#rm-{n}" x="{x-ax:.1f}" y="{y-ay:.1f}" width="{w}" height="{h}"{t}/>'
def P(id,cls,d,lay='landmarks'): return f'<path id="{id}" data-layer="{lay}" class="{cls}" d="{d}"/>'
def mill(id,x,y):
    # seen from the front as the towers are; foot at y+10, sails crossed at the cap
    t=lambda pts:' L'.join(f'{x+a:g},{y+b:g}' for a,b in pts)
    c=(0,-24)
    o=[P(id,'rm-f-paper rm-s-building','M'+t([(-11,10),(-7,-20),(0,-27),(7,-20),(11,10)])+' Z')]
    o.append(P(id+'-door','rm-f-ink',f'M{x-3},{y+10} L{x-3},{y+4} L{x},{y+1} L{x+3},{y+4} L{x+3},{y+10} Z'))
    for i,(dx,dy) in enumerate([(.94,.34),(-.34,.94),(-.94,-.34),(.34,-.94)],1):
        n=(-dy,dx);q=lambda r,s:(round(c[0]+dx*r+n[0]*s,1),round(c[1]+dy*r+n[1]*s,1))
        o.append(P(f'{id}-sail-{i}','rm-f-paper rm-s-decoration','M'+t([q(8,0),q(8,7),q(22,7),q(22,0)])+' Z'))
        o.append(P(f'{id}-arm-{i}','rm-s-building','M'+t([q(0,0),q(22,0)])))
    return o
def plat(id,x,y):
    o=[]
    for i,(a,b) in enumerate([(-1,-1),(1,-1),(1,1),(-1,1)],1):
        pts=[(5,8),(8,5),(14,11),(11,14)]
        o.append(P(f'{id}-pillar-{i}','rm-f-paper rm-s-building','M'+' L'.join(f'{x+a*u},{y+b*v}' for u,v in pts)+' Z'))
    return o
def pil(id,x,y,s): return f'<rect id="{id}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{x-s/2:g}" y="{y-s/2:g}" width="{s}" height="{s}"/>'
def group(pref,mills=(),towers=(),pf=None,rocks=(),trees=(),pillars=()):
    o=[]
    if pf:o+=plat(pref+'-platform',*pf)
    for i,p in enumerate(pillars,1):o.append(pil(f'{pref}-column-{i}',*p))
    items=[(y,use('rock',x,y+8,k,f'{pref}-rock-{i}',flip=f)) for i,(x,y,k,f) in enumerate(rocks,1)]
    items+=[(y,use(f'tree-bare-{n}',x,y,k,f'{pref}-tree-{i}',flip=f)) for i,(x,y,n,k,f) in enumerate(trees,1)]
    items+=[(y+6,use('tower',x,y+6,1,f'{pref}-tower-{i}','landmarks')) for i,(x,y) in enumerate(towers,1)]
    items+=[(y+10,'\n'.join(mill(f'{pref}-windmill-{i}',x,y))) for i,(x,y) in enumerate(mills,1)]
    return '\n'.join(o+[s for _,s in sorted(items)])
G={
'west':group('west',[(555,800)],[(429,908)],(640,736),[(648,824,1,0)],
  [(456,876,1,1,0),(474,893,2,1,0),(427,879,2,.95,1),(588,793,2,1,0)]),
'north':group('north',pf=(1216,640),pillars=[(1010,626,8),(1106,678,8),(1135,722,8),(908,847,8),(1037,627,6),(1017,697,6),(1042,712,6),(1106,757,6),(909,815,6),(937,846,6),(1042,748,6),(1131,751,6),(1004,715,6),(1102,645,8)]),
'south':group('south',(),[(821,1299),(847,1326),(1006,1416)],(928,1216),[(777,1203,1,0),(946,1318,1.05,1)],
  [(720,1209,2,.95,1),(748,1244,2,1,0),(805,1392,1,.95,1),(842,1273,2,1,0),(870,1198,2,.95,1),(1016,1389,2,.95,0),(959,1258,2,1,1)]),
'east':group('east',[(1398,1040),(1535,1094)],[(1473,1310)],(1600,1024),
  [(1448,1006,1,0),(1592,1224,1,0),(1387,1405,1,1),(1617,1086,1,1),(1448,1281,1,0),(1571,1202,.95,0),(1440,1031,.9,1)],
  [(1612,1240,1,1,0)]),
}
t=open('decor.svg').read()
for a,b in G.items():
    t=re.sub(rf'(<g id="area-{a}"[^>]*>)\n.*?</g>',lambda m:m[1]+'\n'+b+'\n</g>',t,flags=re.S)
open('out/decor.svg','w').write(t)
