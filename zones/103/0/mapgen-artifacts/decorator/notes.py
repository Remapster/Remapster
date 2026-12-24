import json
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='roads-at-data-place': x['text']=x['text'].replace('to the Selbina gate','and then down towards Selbina')
    if x['id']=='selbina-label': x['text']="The peninsula leaves little room. The Selbina arrow starts at the end of the drawn way and points southwest, as the way does, and the name stands below the way. `labels` says a grid line runs through it: only the empty foot of its text box reaches y 1216, the letters end about 9 px above the line."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
 {"id":"F001","reply":"fixed","text":"palm-nw-3 is 12 px further west and palm-north-1 is 7 px further south; both stand free of the cliff. Their neighbours moved a little with them, so that the groups keep their spacing.","changed":["palm-nw-1","palm-nw-2","palm-nw-3","palm-north-1","palm-north-2"]},
 {"id":"F004","reply":"fixed","text":"The arrow now starts about 7 px from the end of the way and points southwest, as the way does there. The name is 3 px lower, so there is paper between the way and the S, and it stays off the cliff and the sea. `labels` still says that the grid line y 1216 runs through it: that is the empty foot of the text box; the letters end about 9 px above the line. Moving it back up would bring the S against the way again.","changed":["exit.zone_line:z2v4"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nThere were no remarks and no findings.","round r1\n\nThere were no remarks. Findings of this round:\n- F001: two palms moved clear of the cliff, and their neighbours a little with them.\n- F004: the Selbina arrow starts at the end of the way; the name stands lower, clear of it.\n- The sea follows the cartographer's new coast lines.")
a=r.index('- Selbina: the arrow'); b=r.index('\n',a)
r=r[:a]+"- Selbina: the empty foot of the text box touches a grid line, so `labels` names it; the letters are clear of it."+r[b:]
open('out/report.md','w').write(r)
