import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='extra-towers':
        e['text']=e['text'].replace('the lighthouse at (1574,655)','the lighthouse at (1577,655)')+" The lighthouse is at 90 % size too: at full size, 5 px further east, its head touches the shore in the north-east."
h.append({"id":"shut-gates","for":["reviewer"],"applies_to":{"box":[540,520,1230,1390]},
"text":"The gates _2b0 (797,533), _2b1 (1212,820), _2b2 (642,897) and _2b3 (560,1377) have the two thin lines of R-03, plain, as ticket-2026-12-31 asks. The 3D view shows the same shut wooden grille at all four. The ways are 6 to 7 px wide, so the lines are 2.5 px apart. The palisades end at the gate in line with it, so the two lines and the palisade ends together look like a small box from afar. That is the rule's own measure, no door symbol."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F006","reply":"fixed","text":"The lighthouse stands clear of the shore on both sides. Moved 5 px east at full size, its head touched the shore in the north-east, so it is now at 90 % size, as tower-ludiwa is, with its middle 3 px further east and its foot at about y 670.","changed":["lighthouse"]},
{"id":"F007","reply":"fixed","text":"The arrow and its name moved down 9.4 px together. The arrow now runs at y 911, in line with the middle of the tunnel's end. The name stays between the grid lines at y 832 and 960.","changed":["exit.zone_line:z2b2"]}
],open('out/replies.json','w'),indent=2)
L=json.load(open('out/labels.json'))
for l in L['labels']:
    if l['id']=='exit.zone_line:z2b2': l['note']+='; moved down 9 px with its arrow, to the middle of the drawn tunnel (F007)'
json.dump(L,open('out/labels.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
a,b=r.index('## This round'),r.index('## The map')
r=r[:a]+"""## This round

- ticket-2026-12-31: the four shut gates, _2b0 in F-4, _2b1 in I-6, _2b2 in E-7 and _2b3 in D-11, each have two thin lines across the way, plain between them (R-03). All four are the same shut wooden grille in the 3D view.
- F006: the lighthouse is clear of the shore on both sides. 5 px east alone made its head touch the shore in the north-east, so it is also 10 % smaller.
- F007: the west exit's arrow and name are 9 px lower, in line with the end of the tunnel.
- memjar-drop-arrow: done in the last run, unchanged.
- All else is as in the last run.

"""+r[b:]
r=r.replace('four one-way arrows.','four one-way arrows; the lines of four shut gates.')
r=r.rstrip()+"\n- The gates are only 6 to 7 px wide. From afar their two lines and the palisade ends look like a small box.\n- That the gates open by examining them is taken from the ticket, not tried in the game.\n"
open('out/report.md','w').write(r)
