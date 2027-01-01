import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map reads well: one way in from Ru'Aun Gardens, a straight corridor with two short flights of steps, and the round arena with its stage and three pillars. The corridor's walls are now one straight line along each side, as the ticket asks, and the narrowing at the west door is kept. Nothing new to raise."
d['remarks']={"cartographer:ticket-2026-12-31":"followed: no pier jog is left from C-10 to J-8, each side is one straight line, and the narrowing at the west door stays"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"Both corridor walls and floor-1 run straight, north from (384,1226) to (1316,923) and south from (410,1304) to (1341,1001); all twelve jogs are gone, the steps end on the new lines, and the narrowing at the west door is unchanged."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("One finding, low, for the cartographer: the pier jogs of the corridor (W-07).","No new finding. F001 (the pier jogs of the corridor, W-07) is fixed, and ticket-2026-12-31 is followed: one straight line along each side, with the narrowing at the west door kept.")
sub("both flights of steps read as steps. Raised: the pier jogs.","both flights of steps read as steps and end on the straight walls. Nothing raised.")
sub("there is floor between each pillar and the stage.","each pillar stands clear of the stage edge, the south one by only about 5 px; people walk over that edge, so no way is shut.")
sub("- The pier jogs are real and mark the arches. W-07 says such bumps \"can go\", so an editor may prefer to keep them.\n","- The piers are real (0.5 yalm deep) and now left out, by W-07 and the ticket. Sister arena 180/104 is not in this folder, so I could not compare the two drawings (T-07).\n")
open('out/report.md','w').write(r)
