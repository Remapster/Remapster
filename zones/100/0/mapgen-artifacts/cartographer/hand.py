import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='small-ruins':
        e['text']="Ruined field walls of about 24 px or more in all are drawn, though the game map has only the long one. Shorter ones are left out as small. New in this run, by ruined-walls-three-more: wall-15 (I-11), wall-16 (H-11) and wall-17 (F-10). The walkable data runs through all three, but the height map shows them standing; the floor goes on round them."
    if e['id']=='tree-on-ruin':
        e['text']="By F009, tree.31 stood over wall-t6740a: if it still does, move that tree a little."
i=[e['id'] for e in h].index('tree-on-ruin')
for n,(w,b) in enumerate({'wall-15':[1202,1372,1226,1389],'wall-16':[1005,1404,1022,1428],'wall-17':[812,1331,836,1348]}.items()):
    h.insert(i+1+n,{"id":"new-ruin-"+w,"for":["decorator"],"applies_to":{"box":b},"text":w+" is new here, by ruined-walls-three-more. Clear any tree, tuft or label that stands on it."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); print(len(h))
