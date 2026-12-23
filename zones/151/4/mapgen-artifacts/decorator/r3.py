import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"north-drop-mark","for":["reviewer"],"text":"The red line on the ledge at y 588 and the triangle pointing north mark the one-way drop of about 6 yalm down to map 2. They lie on the cartographer's ledge line on purpose.","applies_to":{"box":[984,574,1000,596]}})
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F005","reply":"fixed","text":"A red line now lies on the ledge at y 588, with a red triangle north of it pointing north, down the drop to map 2.","changed":["drop-line","drop-arrow"]}],open('out/replies.json','w'),indent=1)
n=open('out/notes.md').read().replace("No notes or findings to answer.\n\n","").replace("Both corridor ends stay open and unnamed.","The corridor ends stay unnamed.")
open('out/notes.md','w').write(n+"\n## Round 3\n\n- F005: fixed. The one-way drop to map 2 at the north end of the corridor has a red line on the ledge and a triangle pointing north.\n- The rest of the decor and the label are unchanged.\n")
