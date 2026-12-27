import re,json
p='out/decor.svg'; s=open(p).read()
s,n=re.subn(r'<path id="stairs-round"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='place.lilac-tower']+[{"id":"place.lilac-tower","type":"place","anchor":{"map":[1056,742]},"label":{"text":"Lilac Tower","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1026, 368) as ~Lilac Tower~ under the title; stands above the middle chamber instead, as F002 asks"}]
json.dump(d,open(p,'w'),indent=2)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='lilac-tower-subtitle']
for e in h:
    if e['id']=='dome-simplified': e['text']=e['text'].replace("The sunken floor's south side is a ramp and has no stair lines.","The low step round the sunken floor has no stair lines, as on the other maps of the zone (F003).")
json.dump(h,open(p,'w'),indent=2)
json.dump([
{"id":"F002","reply":"fixed","text":"Lilac Tower is now a place label above the middle chamber, between the two wings, centred at (1056, 742), between the grid lines at y 704 and 832.","changed":["place.lilac-tower"]},
{"id":"F003","reply":"fixed","text":"The two stair lines north of the dome are taken out.","changed":["stairs-round"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 194/2, round r1

## Findings
- F002: Lilac Tower is now a place label above the middle chamber, between the two wings.
- F003: the two stair lines in the round chamber are taken out.

## On the map
- Stairs: the three long corridors (west, east, south) and the steps of the six platforms.
- Landmark: the domed machine in the round chamber, two circles with paper inside.
- Labels: Lilac Tower, and the exit East Sarutabaruta where the game map prints it.
- No water, woods or gold buildings: the brief and the game map show none.

## Unsure of
- The machines on the six platforms are left out, as they are only about 2 px wide.
- The long flights have one line per 5 px, fewer than the real steps (F-08).
""")
