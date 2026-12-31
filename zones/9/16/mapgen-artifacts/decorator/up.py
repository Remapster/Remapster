import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='west-wall-corners']
for e in h:
    if e['id']=='elevator-label': e['text']=e['text'].replace('which goes to map 9/0,','which goes to map 9/105 by the brief,').replace('The small circle of the last run is gone: the','The')
h.append({"applies_to":{"box":[1120,848,1152,944]},"for":["reviewer"],"id":"portal-waves-drawn","text":"By remark portal-waves two waves lie across the east corridors: portal-north, purple, at (1136, 864), and portal-south, white, at (1136, 928). Both have their own size, 26 by 20 px, turned by 90 degrees, and reach from wall to wall. No name or mark says where they lead, as the remark asks. The game's map shows neither portal, and draws the bend behind them, which is left off on purpose (corridors-fade-behind-portals)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/labels.json'; s=open(p).read(); assert 'a way to map 9/0;' in s
open(p,'w').write(s.replace('a way to map 9/0;','a way to map 9/105;'))
