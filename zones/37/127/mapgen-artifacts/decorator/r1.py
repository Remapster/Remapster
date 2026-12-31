import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='dais-outline']
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Both outlines are taken out, so the dais is plain floor. The four stair lines stay, as they show the rise.","changed":["dais-west","dais-east"]},
{"id":"F002","reply":"fixed","text":"The arrow now starts at y 1425, where the drawn floor ends (gap 66 in place of 92), and the name moved up by the same 26 px. It stays between the grid lines at y 1472 and 1600.","changed":["exit.zone_line:z110"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace(', r0\n',', r1\n',1)
s=s.replace("- The dais before the north archway: its outline and four stair lines.","- The steps of the dais before the north archway: four stair lines. The dais itself is plain floor.")
s=s.replace("at its given place; it is clear of all lines.","26 px above its given place, with its arrow from the end of the drawn floor; it is clear of all lines.")
s=s.replace("## Drawn","## Findings of r1\n- F001: fixed. The two lines round the dais are out; the stair lines stay.\n- F002: fixed. The arrow starts at the end of the drawn floor, and the name moved up with it.\n\n## Drawn",1)
open(p,'w').write(s)
