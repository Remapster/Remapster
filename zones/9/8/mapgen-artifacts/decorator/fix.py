import re,json
p='out/decor.svg'; s=open(p,encoding='utf-8').read()
t=open('style/tokens.css',encoding='utf-8').read().strip()
s=re.sub(r'(<style id="rm-tokens">\n).*?(\n</style>)',lambda m:m[1]+t+m[2],s,flags=re.S)
open(p,'w',encoding='utf-8').write(s)
p='out/labels.json'; d=json.load(open(p))
d['labels'][0]['note']="gamemap: printed at (938, 1532), two lines, left edge x 804"
json.dump(d,open(p,'w'),indent=2)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='exit-name-spelling']
for e in h:
    if e['id']=='no-other-decor':
        e['text']="There is no water, and the rooms and halls are left empty: the game's map draws nothing in them. The ring in the hub floor and the frames in the rooms are 0.25 yalm steps the game's map does not draw, so they are left out. The one thing drawn beside the hub arcs is the stairs, see stairs-south-drawn."
h.append({"id":"stairs-south-drawn","for":["reviewer"],"text":"Stairs by F-08, though the game's map draws none: 20 lines for the first flight (y 1230-1325) and 6 for the second (y 1348-1373), 5 px apart, so fewer than the real steps. The gap between them is the level landing. The lines stop where the way past the exit begins to fade.","applies_to":{"box":[880,1226,912,1378]}})
json.dump(h,open(p,'w'),indent=2)
