import json
p='out/drawing.svg'; s=open(p).read()
for a,b in (('M812,1173 L812,1174 L812,1209 ','M820,1193 L812,1193 L812,1209 '),('L820,1209 L820,1176 L821,1173 L822,1173"','L820,1209 L820,1193"')):
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='f9-end']
h.append({"id":"f9-end","for":["decorator","reviewer"],"text":"The lowest ridge tunnel that comes up from the south ends closed at 816,1193 here, on purpose: this zone has an end piece there (row 8 of the brief's table) and solid rock up to the tunnel at y 1172. On the original it runs through.","applies_to":{"box":[806,1168,828,1240]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s=s.replace("The drawing is unchanged in this run.","One change in the drawing: the end of a tunnel in F-9.",1)
a="- I compared the whole preview with the game map and found nothing else to change.\n"; assert a in s
s=s.replace(a,"""- **Row 8 of the brief's table (F-9), changed:** the ridge tunnel from the south ran on to the tunnel at y 1172, as on the original. Here it ends closed at (816, 1193): there is no floor between the two, and in 3D rock stands there. The last run had missed it. I shortened wall-93 and wall-94 and drew the end.
- **Rows 7 and 16 to 20:** I looked at these against the texture maps. The drawing fits, and nothing changed.
- I compared the whole preview with the game map and found nothing else to change.
""")
open(p,'w').write(s)
