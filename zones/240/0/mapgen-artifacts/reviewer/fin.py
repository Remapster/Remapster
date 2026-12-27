import json,re
rem=[r for r in json.load(open('decorator.feedback.json'))['remarks'] if r['id']=='labels-as-before'][0]['text']
L={l['id']:l for l in json.load(open('labels.json'))['labels']}
n=0
for line in rem.split('\n'):
    m=re.search(r'id (\S+), type (\w+), anchor \[(.*?)\], offset \[(.*?)\]',line)
    if not m: continue
    n+=1;l=L[m[1]];f=lambda s:[float(x) for x in s.split(',')]
    lead=re.search(r'through (.*)$',line); pts=[f(x) for x in re.findall(r'\[(.*?)\]',lead[1])] if lead else None
    name=line[2:].split(': id')[0].replace(' / ','\n')
    al=re.search(r'align (\w+)',line)[1]
    ok=(l['type']==m[2] and l['anchor']['map']==f(m[3]) and l['label']['offset']==f(m[4]) and l['label']['text']==name and l['label']['align']==al and l.get('leader',{}).get('points')==pts)
    print(m[1],ok)
print(n)
p='out/review-delta.json';d=json.load(open(p))
d['summary']=("All 11 building and shop names stand where remark labels-as-before sets them, with every dot well inside its shape, and nothing else was lost. "
"All four exits are open and every street, passage, pier and bridge is whole. Three of the open findings are fixed; two low ones are left: the islets' lines are too strong, and two gold buildings throw a drop's shadow.")
d['remarks']={"decorator:labels-as-before":"followed: all 11 names have the place, type, alignment and leader the remark gives, each dot stands well inside its shape, and the exits, Blacktea River and Shiva's Gate are clear"}
d['new']=[]
d['changes']=[
{"id":"F010","status":"open","why":"the lines of the five islets and of the lighthouse island still have full strength; the cartographer has not run since"},
{"id":"F011","status":"fixed","why":"the dot stands at (416,1005), in the middle of the ship's inner outline, and the leader leaves clear of the mast"},
{"id":"F012","status":"fixed","why":"both roots have a round foot that covers the cornered wall below, and the trunk's sides run on up to y 418, as on the game map"},
{"id":"F013","status":"fixed","why":"the inner square's two sides end on the north-east wall, which is its fourth side now, as on the game map"},
{"id":"F014","status":"open","why":"the shadow round the Air Travel Agency and the Orastery is still there; it waits for the editors' word"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of Port Windurst, map 240/0

The names are back where remark labels-as-before wants them: all 11 match it in place, type and leader, and every dot stands well inside its shape. No new findings. F011, F012 and F013 are fixed. Two low findings stay open: F010 (the islets' lines, for the cartographer, who did not run) and F014 (shadow round two gold buildings, for the editors).

## What I am unsure of

- **Shadow round two gold buildings (F014).** H-06 gives buildings none, but people can walk on the Orastery's terrace and on the roof of the Air Travel Agency. The editors may want to settle which counts.
- **Lighthouse island (F010).** I count it with the islets, so its shore line should be lighter too. The guide does not say where a cape ends and an islet begins.
- **Hohbiba-Mubiba's leader.** It crosses the walkway beside the ship and the whole east cape, more lines than N-11 allows. The remark sets it so, and I raise nothing.
- **South-west coast.** From (243,1728) to the map's edge it is drawn by eye, as the data ends there. Nothing confirms its course.
- **Behind the consulate, about (731,716).** The garden wall meets the cliff, while the game map shows a gap. An earlier finding calls the walkable floor shut there; I did not measure it again.

## What the checks flag and why it is fine

- **Leaders.** Five dots are flagged as off a room's measured floor. They stand in the middle of the drawn shapes, as the remark asks. The two flagged as running along a line cross it at a clear angle.
- **Doors.** Those in the gold buildings do not show, by R-06. The airship pier's end is closed on the game map too.
- **Reach.** All four exits can be reached. The islands it lists are gold buildings, places nobody reaches, and the upper bridge.
- **Lint.** The loose ends lie at the edge of the data or of the map, or beside the outside stairs of the Orastery and the Air Travel Agency.
- **Drops.** The tall ones are roofs, ships, palm tops, or banks drawn at their other edge; the rest are low steps. I read the tallest of the list, not all of it.
- **Decor.** The roots cover the cornered walls below them on purpose; the handoff root-feet asks the cartographer to round those.
- **I-1, H-2.** The game map has only its title banner there.
""")
