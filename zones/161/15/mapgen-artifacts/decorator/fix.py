import subprocess,json
K=0.3
for n,x,y,a in [('hall-north-e',1004,951,180),('hall-west-s',968,1004,-90)]:
  subprocess.run(['./mgpy','svgq.py','add','great-hall',f'<use id="drop-{n}" data-layer="decorations" href="#rm-one-way" x="{x-44*K:.1f}" y="{y-21*K:.1f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({a} {x} {y})"/>'],check=True)
ids=['drop-hall-'+s for s in 'north-w north-e south-w south-e west-n west-s east-n east-s'.split()]
json.dump([{"id":"F003","reply":"fixed","text":"Eight rm-one-way arrows at K 0.3, one across each edge, from the quarter down into the arm, staggered and clear of the hole. Six stand at your points. Two are moved along their edge, off the grid lines at y 960 and x 960: north arm (1004, 951) in place of (1004, 960), west arm (968, 1004) in place of (960, 1004).","changed":ids}],open('out/replies.json','w'),indent=2)
p='out/handoff.json';d=json.load(open(p))
for e in d:
  if e['id']=='hall-ledges-no-arrows':
    e['id']='hall-ledge-arrows'
    e['text']="Eight red one-way arrows at K 0.3 stand at the ledges of the great hall (4 down to 0), as finding F003 asks, with the ids drop-hall-<arm>-<side>. They rest on E-09, stops.geojson and the 3D view; no try in the game is known here. balcony-drop-arrows does not name them. Whether the alternate 138/3 has arrows at these ledges already, under other ids, cannot be seen from this sandbox: check it, so that none stands there twice."
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md';t=open(p).read()
t=t.replace("There were no findings to answer. The stairs","## Findings\n\n- **F003**: fixed. Eight red one-way arrows at K 0.3 at the ledges of the great hall, from the raised quarters into the sunken cross. Two of them stand 8 to 9 px from the points the finding gives as examples, to keep off the grid lines.\n\nThe stairs").replace(", r0",", r1")
a=t.index("- **Ledges of the great hall**");b=t.index("- **Pillars")
t=t[:a]+"- **Ledges of the great hall**: the arrows rest on the data and the 3D view; no try in the game is known. Whether 138/3 already has arrows there under other ids could not be checked.\n"+t[b:]
open(p,'w').write(t)
