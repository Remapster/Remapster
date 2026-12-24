import json
json.dump([
{"id":"F004","reply":"fixed","text":"Moved onto the banks: crystal-1 11 px west and 16 px south, crystal-2 9 px west and 11 px north, crystal-3 13 px west and 13 px north. None of them covers the path now, and a strip of floor shows past each pit. At the southern pit the top of trunk-14 also covered the way under the ring, so that trunk is shorter now. crystal-4 is unchanged.","changed":["crystal-1","crystal-2","crystal-3","trunk-14"]},
{"id":"F005","reply":"fixed","text":"Moved 0.4 px up, not 2 px: the wall above, wall-t6e8b5, is as near as the one below. The label now keeps 3 px from both and the label check is clear.","changed":["exit.zone_line:z3d6"]}
],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='pits-as-crystals': x['text']=x['text'].replace("The four crystal pits carry a crystal stencil, where","Each of the four crystal pits has a crystal stencil; three of them stand on the bank beside the pit, so that the path past it stays clear. There")
    if x['id']=='pits-as-crystals': x['text']=x['text'].replace("There the game map has","The game map has")
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md';t=open(p).read()
t=t.replace("round r0\n\nNo remarks and no findings were open.","round r1\n\n## Findings\n- F004: fixed. Crystals 1 to 3 stand on the bank beside their pits, and trunk-14 is shorter, so the path past each pit is clear.\n- F005: fixed. The label Dragon's Aery keeps 3 px from the walls above and below it. There is no room for more.\n\nThe changed walls asked for nothing else.")
t=t.replace("- A crystal at each","- A crystal beside or on each").replace("- The crystals are taller than their pits and cover a little of the path beside them, most at (1201, 1231).","- The crystal at (1201, 1231) is taller than its pit and covers a little of the path. The other three stand beside their pits, so those pits look empty.")
t=t.replace("it is wrapped and stands 2.6 px from a wall, where the guide asks for 3.","it is wrapped and fills the gap between two walls.")
open(p,'w').write(t)
