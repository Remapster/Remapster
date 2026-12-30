import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if not e['id'].startswith('step-') and e['id']!='way-e7-covered']
S=[('b7','B-7','ledge-76',[238,842,256,876],'east',"tunnel-steps","On the high side lies the way to 62/2."),
('e7','E-7','ledge-75',[641,842,660,876],'west',"tunnel-steps","Tried in the game: down only. On the high side lies the way to 62/2."),
('h5','H-5','ledge-77',[1068,649,1088,684],'east',"tunnel-steps","The high side leads to H-6."),
('m6','M-6','ledge-78',[1644,724,1664,759],'east',"tunnel-steps-m6-g12","By the floor data another way leads back round, a long one."),
('g12','G-12','ledge-79',[832,1481,852,1516],'west',"tunnel-steps-m6-g12","By the floor data another way leads back round.")]
for k,c,i,b,d,r,x in S:
    h.append({"id":"step-"+k,"for":["decorator","reviewer"],"meant":True,"applies_to":{"box":b},
    "text":f"{c}: {i} is a ledge right across the tunnel, asked for in {r}. It is a drop of 4.5 to 5.5 yalms and no closed wall: people jump down towards the {d} and cannot get back up it. It needs the red one-way arrow (E-09), pointing {d}, small enough for the narrow tunnel. {x}"})
h.append({"id":"way-e7-covered","for":["decorator","reviewer"],"applies_to":{"box":[668,850,708,878]},
"text":"The way to 62/2 at E-7 is marked as covered, so its sides are dashed: rock closes over it, as at B-7, where the same tunnel piece had dashes already."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
