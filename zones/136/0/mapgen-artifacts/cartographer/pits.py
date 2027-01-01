import re,json
p='out/drawing.svg';s=open(p).read()
for i in (1,2,3):
    a=f'id="wall-{i}" class="rm-s-wall" data-layer="walls" d="'
    assert s.count(a)==1
    d=re.search(re.escape(a)+'([^"]*)"',s)[1]
    print(i,'ring in floor:',s.count(d)-1)
    s=s.replace(a,a[:-3]+'data-pit="1" d="')
open(p,'w').write(s)
p='out/handoff.json';h=json.load(open(p))
e=next(x for x in h if x['id']=='ponds');e['id']='pits'
e['text']='The three hollows wall-1 (1232, 848), wall-2 (944, 1328) and wall-3 (1040, 1104) are dry pits and no ponds, by the remark dry-hollows-pits, which goes before the table "Hollows with water" in the brief and the later sentence of W-12. Each is one closed wall line with data-pit="1" and a hole in the floor; compose fills it brown. No rm-f-pond fill belongs in them: one left from the last run has to go. The three small holes wall-85 to wall-87 are holes still.'
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
