import json
from shapely.geometry import shape,Point
w=[(shape(f['geometry']),f['properties']['piece'],f['properties']['h']) for f in json.load(open('walkable.geojson'))['features']]
for p in((614,1300),(614,1312),(617,1325),(612,1330),(1330,1380),(1520,1510),(1448,1440)): print(p,[(q,h) for s,q,h in w if s.contains(Point(p))])
P='out/handoff.json';h=json.load(open(P));d={e['id']:e for e in h}
def box(*b): return {'box':list(b)}
R=['reviewer'];DR=['decorator','reviewer']
def put(i,to,b,text,meant=False):
    e={'id':i,'for':to,'applies_to':b,'text':text}
    if meant:e['meant']=True
    if i not in d: h.append(e)
    d[i]=e; h[:]=[e if x['id']==i else x for x in h]
put('closed-hills',DR,box(539,1087,1657,1592),"Five hills nobody can walk onto have a closed outline and no floor inside (H-03, F-05, #84): J-9 with its arm in I-9 and J-10, D-10, K-11 to K-12, L-11 to L-12, and L-9 to M-9. Heights and mg view show cliffs of about 20 yalms and no climbing marker. No height tone, tufts or trees of the floor belong inside. The covered way under the J-9 hill leaves an opening of 15 px at its mouth at 1236,1237. The hill in L-9 to M-9 had floor since F004: it is taken out on purpose, its lines stay.")
put('climbed-hills',DR,box(424,1012,808,1528),"The high ground in D-8 to E-10 and in E-12 to F-12 stays floor though svgq reach calls it an island: climbing markers at 537,1024 and 666,1457 stand at its cliffs, so people climb up. Lines at full strength.",True)
put('climbed-terraces',DR,box(1300,560,1494,852),"The terrace in K-5 to K-7 (height 60) and the basin in it (height 40) stay floor: people climb up at 1380,848 and on at 1442,729. Their lines are now at full strength, no longer pale. The closed shape at 1346,799 is a rock.",True)
put('plateaus-unreached',DR,box(990,550,1500,1090),"The north plateau (height 20) and the small terraces north of it, to J-5, cannot be reached but stay floor with pale lines (F-03): they are no hills. The land west, north and east of the plateau is higher, and the game map draws it as open ground. The spurs in G-8 and I-8 are part of it.",True)
put('lower-river-terraces',R,box(933,1473,1115,1649),"The two terraces along the lower river (height -40) cannot be reached but stay floor (F-03): they lie at the bottom of the valley, under the ground beside them, and are no hills.",True)
put('ledge-j12',R,box(1250,1540,1310,1602),"The ledge in J-12 (height 0) cannot be reached but stays floor (F-03): it is a step in a slope, 20 yalms under the ground east of it, and no hill.",True)
put('volcano',DR,box(1022,730,1225,942),"The mountain with the crater on the north plateau has no wall line and lies on plain floor on purpose: the game map draws a mountain here and no outline. Nobody can climb it, but it is a landmark, not a closed hill of the maze, and the ground round it is unreached too. It needs a mountain as landmark to make sense.")
put('hollows',R,box(610,753,1439,1219),"The black shaft in G-6 and the steep hollows at 639,995 (E-8) and 1407,1187 (K-9) are marked as pits (W-12): lower than the ground round them, no way in or out. If the brown reads too strong for the two hollows, take data-pit off them. The hollow at 992,820 is no longer a pit, see home-point-cave.")
put('home-point-cave',DR,box(837,779,1018,908),"The oval hollow in H-6 to H-7 holds the home point (986,846), so it is floor, no pit. A covered way leads to it from a small ledge inside the shaft's rim: mg view shows the cave mouth there with a climbing rope beside it, and the marker at 866,848 is the climb from the way in G-7. The way runs 20 yalms or more under that way, the terrace and the rock in G-7. The game map does not draw it. The lines of terrace and rock run on over it.")
put('river-terraces',R,box(742,650,1018,1036),"The terrace east of the west river, with the shaft in it (height 40), is a separate piece in the drawing but stays floor: the data says players reach it, and the climbing marker at 866,848 stands at its cliff. No opening is missing. The covered way to the home point cuts it in parts for svgq reach only. The west terrace is open to the ledge by the narrow way in E-6.",True)
put('covered-ways',DR,box(916,1080,1260,1304),d['covered-ways']['text'],True)
put('plateau-tone',R,box(930,650,1310,1090),d['plateau-tone']['text']+" The home point's hollow (height 0) may show the plateau's tone for the same reason.")
json.dump(h,open(P,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
new='''# Marjami Ravine

## Run for ticket #84, r0
Each large piece of unreached ground was looked at again, in the heights, the brief, the game map and, for the hills, mg view.
- **Floor taken out, closed outline kept** (H-03, F-05): the hills in J-9 with its arm in I-9 and J-10, in D-10, in K-11 to K-12, in L-11 to L-12 and in L-9 to M-9. The last one had floor since F004; its lines stay. The two pale lines on the outer sides of the hills in the east are now full.
- **Stays floor, as people climb up**: D-8 to E-10, E-12 to F-12, the terrace in K-5 to K-7 and the basin in it. A climbing marker stands at each. Their lines are no longer pale.
- **Stays floor with pale lines, as it is no hill** (F-03): the north plateau and the small terraces north of it, the terraces along the lower river, the ledge in J-12. All lie lower than land beside them.
- **Stays floor under a landmark**: the mountain in I-6 to I-7, which the game map draws without an outline.
- The ways between the hills keep their floor, the dead ends in K-11 and L-12 too.
- The hollow in H-6 to H-7 was marked as a pit, but the home point stands in it. It is floor now, with a covered way from a ledge in the shaft in G-6. mg view shows the cave mouth.
- The rock on the terrace in K-6 has its outline.

### Unsure
- The start of the home point's way at the shaft is small, and its dashes cross other floor.
- The mountain: H-03 read strictly would ask for a closed outline there too.
- The hill in L-11 to L-12 runs into the rim of the map in the east; its line there follows the rim, as on the game map.
- The terrace round the shaft: the data says it is reached, by which way is not clear from the drawing. The climbing marker beside it is the likely one.

# Earlier run

'''
if '#84' not in r:
    r=r.replace('# Marjami Ravine\n\n',new,1)
    r=r.replace('- The unreached hill tops are drawn as floor, as the game map shades them like the rest. The brief would also allow leaving them out.\n','').replace('- The three steep hollows marked as pits: on the game map they are not dark.','- The two steep hollows marked as pits: on the game map they are not dark.')
open('out/report.md','w').write(r)
