import json
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='building.air-travel':
        l['note']+='; 10 px higher than before, off the grid line at y 1088 (N-05)'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
a={l['id']:l for l in d['labels']};b={l['id']:l for l in json.load(open('labels.json'))['labels']}
print('changed',[i for i in b if a.get(i)!=b[i]],len(a)==len(b))
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id']!='islet-lines']
for e in h:
    if e['id']=='labels-as-before':
        e['text']=("Remark labels-as-before sets the place, type and leader of 11 names. Nine are taken over exactly. Air Travel Agency makes room for the airship (remark ships): it stands on three lines left of its leader, whose dot and bend are unchanged, and 10 px above the leader's end, so that no grid line runs through it. The label check still says it crosses wall-15: only the corner of its box does, the letters are clear of the shore. Lighthouse has a leader although the remark says none: an editor placed it by hand later (by_hand), so it stays. Shop names on open water and the smaller type of Fishmonger Landing are meant. The four shops are lettered alike, in the building type (F003). The leader check flags dots as off a room's measured floor; they stand in the middle of the drawn shapes, as the remark asks. water-names.json suggests another place for Blacktea River; the remark keeps it where it is.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
