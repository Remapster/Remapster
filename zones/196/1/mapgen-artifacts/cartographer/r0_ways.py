import re,json
s=open('scratch/with_sides.svg').read()
m=lambda p:[(1984-x,y) for x,y in p]
D=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
L=([(948,810),(948,794),(935,788)],[(935,788),(927,780),(923,772),(923,760)])
R=([(960,810),(960,787),(946,780),(940,777)],[(940,777),(938,776),(935,770),(935,760)])
M=lambda x:([(x,810),(x,774)],[(x,774),(x,760)])
W={10:L,11:R,12:M(986),13:M(998),14:tuple(map(m,R)),15:tuple(map(m,L))}
for k,(a,b) in W.items():
    o=re.search(r'<path id="wall-%d"[^>]*/>\n'%k,s).group(0)
    s=s.replace(o,re.sub(r' d="[^"]*"',' d="%s"'%D(a),o)+'<path id="wall-%d" class="rm-s-trail" data-layer="walls" d="%s"/>\n'%(k+6,D(b)))
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
by['north-doors']['applies_to']['box']=[914,752,1072,816]
by['north-doors'].update(meant=True)
by['north-doors']['text']="The three doors to map 196/15 (_5g2, _5g1, _5g0) stand at 40 yalm in the rock face under the edge of the north deck (60 yalm). The solid line over them is the edge of the deck, a drop of 20 yalm, and not a wall across the doors, so svgq doors calls them shut. As north-ways-bend asks, the ways run on to y 760 and the outer two turn outwards, as the tunnels on 196/15 do. Their sides are dashed walls under the deck, and thinner, paler covered-way dashes past its north wall. The deck's north wall stays solid over them, so svgq reach counts the ends behind it as islands; they are none. compose does not fade these ends by itself, as the deck's edge closes the mouths: the paler dashes stand in for the fade. Each way needs its passage arrow or link, placed in the bay south of the door."
by['bay-mounds']['text']+=" As hall-raised-ground-paper asks, they hold bare paper and no floor: nobody gets onto them."
by['bridge']['text']="The wooden bridge at 51 to 52 yalm over the cavern floor at 40. It touches neither side platform nor the stairs, so nobody gets onto it. As bridge-out-of-reach asks, it is marked as a part nobody can reach: half-strength lines, floor kept. The game map does not draw it."
by['east-platform']['id']='side-platforms'; by['east-platform']['for']=['decorator','reviewer']; by['east-platform']['applies_to']['box']=[928,852,1055,882]; by['east-platform'].pop('meant',None)
by['east-platform']['text']="Both side platforms, at 52 yalm, 12 over the cavern floor, hold bare paper inside full outlines, as hall-raised-ground-paper asks. The tunnels behind them are blocked by fallen rock and left out, as on the game map. The chest at (937, 877) lies at the edge of the west one; put its marker or label on the hall floor beside it if it needs floor."
by['west-bank'].pop('meant',None); by['west-bank']['for']=['decorator','reviewer']
by['west-bank']['text']="Rock bank between the west terrace and the cavern wall, 44 to 53 yalm, bare paper inside its outline as hall-raised-ground-paper asks. A fence along the terrace keeps people off it. The mining point at (941, 917) is on this rock face, next to the terrace; the terrace is the floor beside it."
h=[e for e in h if e['id'] not in('west-mound','east-mound','west-middle-mound','east-middle-mound')]
json.dump(h,open('out/handoff.json','w'),indent=2)
r=open('out/report.md').read()
r=r[r.index('## Drawn'):]
r=r.replace("- The three ways to map 196/15 run on dashed under the north deck.","- The three ways to map 196/15 run on dashed under the north deck and a little past it, the outer two turning outwards.")
i=r.index('- Whether anybody can get'); j=r.index('- The game map rounds'); r=r[:i]+r[j:]
r='''# Gusgen Mines, map 196/1

## This run (regeneration ticket), round r0
All three remarks are done, and nothing else in the drawing changed.
- hall-raised-ground-paper: the four mounds, the two side platforms and the west rock bank have no floor any more. Their outlines are where they were, at full strength.
- north-ways-bend: the outer two ways turn outwards behind the doors and run north to y 760; the middle one goes straight to y 760. A view of map 196/15 from above shows the same bends. Under the deck the sides are dashed walls, past it thinner and paler dashes.
- bridge-out-of-reach: outline and floor of the bridge are marked, and its lines come out at half strength. In the 3D view it touches neither the platforms nor the stairs.

Unsure in this run:
- The ends of the three ways do not fade to nothing. compose fades a way only from an open mouth, and here the deck's edge lies over the doors. The paler dashes stand in for the fade.
- E-02 has solid sides past a passage in a cave, dashed only under a building or an upper floor. Past the deck the sides are dashed here, as the remark asks. An editor may want them solid.
- The mining point at (941, 917) lies on the rock bank and the chest at (937, 877) at the edge of the west platform, both now on or beside bare paper.

The rest is from the run of 2026-12-27.

'''+r
open('out/report.md','w').write(r)
