import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='water-in-pits']
for e in h:
    if e['id']=='terrace-drops':
        e['text']="Four red arrows show the drop of about 10 yalm from the terraces to the hall floor. That people can drop there is read from the heights and the floor, not tried in the game. The arrow at (1159, 921) is mirrored and 10 % smaller, to pass between the wall and the rock (F006)."
json.dump(h,open(p,'w'),indent=1)
json.load(open('out/replies.json'))
