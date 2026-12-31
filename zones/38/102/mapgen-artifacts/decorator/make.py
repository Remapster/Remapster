import re,json
def sq(i,x0,y0,x1,y1): return f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>'
def base(i,cx,cy,h): return f'<rect id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" x="{cx-h}" y="{cy-h}" width="{2*h}" height="{2*h}"/>'
def dia(i,cx,cy,h): return f'<path id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M{cx},{cy-h} L{cx+h},{cy} L{cx},{cy+h} L{cx-h},{cy} Z"/>'
def tuft(n,x,y,k,m=False):
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    return f'<use id="scrub-{n}" href="#rm-tuft" data-layer="decorations" x="{x-12*k:.1f}" y="{y-15*k:.1f}" width="{24*k:.1f}" height="{16*k:.1f}"{t}/>'
g={'platform':[base('pillar-wall',748,716,5),base('pillar-lone',824,680,5)]+
 [tuft(*a) for a in [(1,852,674,1),(2,771,804,1.08,True),(3,852,842,.94),(4,848,884,1.05,True),(5,1140,679,1,True),(6,1306,837,1.06),(7,731,1063,.95),(8,765,1232,1.04,True)]],
'west-ruin':[sq('west-step-1',778,1094,870,1186),sq('west-step-2',786,1102,862,1178),sq('west-step-3',793,1109,855,1171)]+
 [base('west-pillar-'+n,x,y,8) for n,x,y in [('n',824,1087),('w',771,1140),('e',878,1140),('s',824,1194)]],
'east-ruin':[sq('east-step-1',1156,704,1260,808),sq('east-step-2',1170,718,1246,794)]+
 [dia('east-pillar-'+n,x,y,6) for n,x,y in [('nw',1181,729),('ne',1235,729),('sw',1181,781),('se',1235,781)]]}
s=open('decor.svg').read()
for k,v in g.items(): s=re.sub(r'(<g id="%s"[^>]*>\n)'%k,lambda m:m[1]+'\n'.join(v)+'\n',s)
open('out/decor.svg','w').write(s)
L=[{"id":"teleport.altaieu","type":"door","anchor":{"map":[824,1140]},"label":{"text":"Al'Taieu","offset":[-74,0],"align":"right","valign":"middle"},
"note":"brief: table of exits, Al'Taieu (33) at (824, 1140), set by hand, not exact. No zone line, so small and pale beside the ruin (N-02), without arrow"}]
json.dump({"labels":L,"units":"px"},open('out/labels.json','w'),indent=2,ensure_ascii=False)
