import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='north-clearing':
        e['text']="The clearing and its way are missing on the game map. They are drawn from the data on purpose: the clearing is the arena of a Wildskeeper Reive, and players are carried in. Nobody walks in from the way (see arena-closed)."
i=[e['id'] for e in d].index('north-clearing')+1
new=[{"id":"arena-closed","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[886,656,990,770]},
 "text":"Feedback arena-closed: two wall lines, wall-31 at y 738 and wall-32 at y 766, close the narrow way into the north clearing, where the game has an unseen block. The clearing and the piece of way between the lines are islands on purpose, at full strength. No arrow and no exit belongs at either line."}]
d[i:i]=new
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
