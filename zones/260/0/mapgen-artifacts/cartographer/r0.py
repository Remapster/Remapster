import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='islet')
e['for']=['decorator','reviewer','editor']
e['text']=("The small closed line in the middle bay (wall-29) is an islet: land, not a hole. Leave the sea out of it. Its line has full strength on purpose, "
"without data-unreached, as the remark islet-line-full asks: players' guides, by that remark, tell of an island in K-8 reached by watercraft, and the watercraft marker stands on the beach "
"across from it at (1409, 1010). This replaces the earlier note that nobody reaches it. Not proven: nobody has tried it in the game, and the data has no walkable floor on the islet, "
"so none is drawn there. For the editor: can players land on it? If so, should it have floor?")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F002","reply":"refused","changed":[],"text":
"wall-29 stays at full strength, without data-unreached. The remark islet-line-full (by Bev, 2026-12-29) asks for exactly this and answers this finding; feedback ranks above the style guide's rule for parts nobody can reach. "
"What I could check fits it: the zone's only watercraft marker is at (1409, 1010), on the beach across from the islet, and this is the only islet drawn in K-8. "
"What I could not check: the guides the remark cites, and whether players can land; the data has no walkable floor on the islet. "
"The finding rested on my handoff entry islet, which said nobody reaches it; I have corrected that entry and asked the editor there."}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("There were no remarks and no findings.","""This run is for a regeneration ticket. `drawing.svg` is unchanged.

## Remarks and findings

- **islet-line-full** (Bev): followed. The islet's line, `wall-29`, stays at full strength, without `data-unreached`.
- **F002**: refused, as it asks for the opposite of that remark, which ranks higher. It rested on my handoff entry `islet`, which said that nobody reaches the islet. That entry is corrected.
- **The ticket's reasons**, the woods and the nation's banner, are the decorator's. They ask nothing of the walls and floors.""")
r=r.replace("## Unsure\n","""## Unsure

- **The islet.** That players get there by watercraft rests on the remark, which cites players' guides, and on the marker on the beach across from it. Nobody has tried it. The data has no walkable floor on the islet, so it is drawn without floor; an editor should say whether it needs some.""",1)
r=r.replace("someunused","")
open('out/report.md','w').write(r)
