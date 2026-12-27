import re,json,math
s=open('out/decor.svg').read()
def rnd(m):
    p=[tuple(map(float,x.split(','))) for x in re.findall(r'-?\d+,-?\d+',m[2])]
    o=f'M{p[0][0]:g},{p[0][1]:g}'
    for a,b,c in zip(p,p[1:],p[2:]):
        def t(q):
            l=math.dist(q,b);k=min(5,l/2)/l;return f'{b[0]+(q[0]-b[0])*k:.1f},{b[1]+(q[1]-b[1])*k:.1f}'
        o+=f' L{t(a)} Q{b[0]:g},{b[1]:g} {t(c)}'
    return m[1]+o+f' L{p[-1][0]:g},{p[-1][1]:g}"'
s=re.sub(r'(class="rm-s-water_edge" d=")(M[^"Q]*)"',rnd,s)
open('out/decor.svg','w').write(s)
L=json.load(open('out/labels.json'))
P={'region.luremarsh':(1332,978),'region.hexmarsh':(1302,1452),'region.aughtmarsh':(1608,811),'region.rotmarsh':(590,1115)}
G={'region.luremarsh':'(1368, 980); starts where the printed name starts, as our letters are narrower; 2 px higher, clear of the wall below','region.hexmarsh':'(1333, 1452); starts where the printed name starts, as our letters are narrower','region.aughtmarsh':'(1650, 815); starts where the printed name starts, as our letters are narrower; 4 px higher, clear of the grid line','region.rotmarsh':'(561, 1115); ends where the printed name ends, beside its pool'}
for l in L['labels']:
    if l['id'] in P:
        a=l['anchor']['map'];l['label']['offset']=[P[l['id']][0]-a[0],P[l['id']][1]-a[1]];l['note']='gamemap: printed at '+G[l['id']]
    if 'z314' in l['id']: l['label']['offset']=[168,10]
json.dump(L,open('out/labels.json','w'),indent=2)
json.dump([
 {"id":"outpost-dot","for":["reviewer"],"text":"The leader of Outpost ends on no drawn floor because the house is an outline with paper inside that nobody enters (R-02). The dot stands in its middle, as the red mark of the game map does.","applies_to":{"box":[1396,719,1417,740]}},
 {"id":"roads-end-open","for":["reviewer"],"text":"The three roads end in the open, as on the game map and in the texture. Between them the game has narrow wooden boardwalks near (645, 1278), (828, 1267), (1155, 968) and (1341, 1063). The game map does not draw them, so they are left out.","applies_to":{"box":[620,1040,1365,1310]}},
 {"id":"pool-without-name","for":["reviewer"],"text":"The pool south of the outpost has no name on the game map. Aughtmarsh is printed east of it, beside the narrow way in the east, where there is no water. It is a region label, and so are the other four names, which the game map prints in the same lettering.","applies_to":{"box":[1355,750,1700,840]}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Pashhow Marshlands, map 109/0, decorator, r0

No feedback and no findings came with this round.

## Drawn

- **Water**: the five green pools of the game map, in the pond colour. On the bank side they run up to the wall. Toward the open marsh each has a thin edge of its own.
- **Roads**: the three light roads of the game map, on the line of the trodden track in the texture, 8 px wide.
- **Outpost**: the house has the paper colour inside, as nobody can enter it.
- **Names**: Hoaxmarsh, Rotmarsh, Luremarsh, Hexmarsh, Aughtmarsh and Outpost, near where the game map prints them, and the three exits. The game map does not print Beadeaux; the name comes from the exits.
- No stairs, woods or trees: the game map draws none.

## Unsure

- The five marsh names are region labels. Four of them stand beside a pool and could be water names instead. The game map prints all five alike, and Aughtmarsh has no pool.
- Four wooden boardwalks between the roads, and the watchtower and fence at the outpost, are left out, as the game map does not draw them.
- The leader of Outpost crosses the marsh between two small mounds, with about 5 px of room on each side.
""")
