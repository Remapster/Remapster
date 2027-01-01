import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
  if e['id']=='skyrend-west':
    e['meant']=True
    e['text']="A row of boulders, over 2 yalms high, closes the neck from rock to rock at x 377 to 382, so wall-3 runs across it at x 380. The ground behind it, to the straight edge at x 320, is a part nobody can reach: its floor stays and its line, wall-965, is paler. Nothing that invites players there, such as a label or an arrow, belongs on it. The game map ends at about the same place as the boulders."
  if e['id']=='gates':
    e['text']="The three gate houses are drawn as pairs of towers, with the way between them widened from about 5 to 8 px. The game map does not draw them. The other two are at 1535,542 and 384,1820. In each, the northern gate is down and fills the way from tower to tower: _2h0 at 1312,455, _2h1 at 1536,539 and _2h2 at 384,1817. These take the mark of a shut gate (R-03); walls and floor go on through them. The southern gate of each house, about 6 px further south, is raised and takes none. Nor does the hut's door, _2h3."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"Seen again in mg view from both sides and from above: the boulders close the neck from rock to rock. wall-3 now runs across it, from 380,1017 by 379,1024 to 381,1031, at full strength. The line round the ground west of it is a piece of its own, wall-965, with data-unreached=\"1\"; the floor there stays as it was. The handoff skyrend-west now says that nobody reaches this ground.","changed":["wall-3","wall-965"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
i=s.index('## This round'); j=s.index('# The whole drawing')
s='# Grauberg [S], map 89/0, round r0 of the regeneration ticket\n\n## This round\n- F007: the neck west of Skyrend is closed by a natural wall at the boulders, x 380. The ground behind it keeps its floor and has a paler line.\n- The ticket (R-03): the gates _2h0, _2h1 and _2h2 each stand shut from tower to tower in the 3D view. Walls and floor already go on through them, so the drawing needs no change there. The marks are the decorator\'s, and the handoff names the places. The second gate in each gate house is raised, and _2h3 is the door of a hut: neither gets a mark.\n- Nothing else was changed.\n\n'+s[j:]
old=[l for l in s.split('\n') if l.startswith('- Remark skyrend-west')][0]
s=s.replace(old,'- Remark skyrend-west: floor is drawn to x 320, further than on the game map, as a part nobody can reach behind the boulders. The land beyond is left out.')
s=s.rstrip()+'\n- Whether a player opens the three gates by examining them: the 3D view shows them shut, not how they open.\n'
open(p,'w').write(s)
