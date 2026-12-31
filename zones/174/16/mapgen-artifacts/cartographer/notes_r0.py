import json
h=json.load(open('out/handoff.json'))
i=[e['id'] for e in h].index('pit-ne')
h[i:i+1]=[{"id":"pond-ne","for":["decorator","reviewer"],
"text":"The hollow in the north-east, at (1172, 780), is a pond and no pit (remark hollows-with-water, W-12). The closed line wall-3 is its edge, in its old place and size, with no pit mark and no floor inside. Decorator: fill the whole of wall-3 with the pond colour, rm-f-pond (S-03). This takes back the older handoffs named pit-ne, the surveyor's and the cartographer's: they call it a dry pit and say to draw no water. The floor data has deep water at the bottom, at -33 to -39 yalm; the 3D view does not show this water.",
"applies_to":{"box":[1153,760,1191,803]}},
{"id":"pond-rim","for":["editor","reviewer"],
"text":"The brief's table Water lists 76 square yalm of water at -31.4 to -30.8 yalm in the box (1137, 774) to (1179, 816). Part of that box is the sand bowl south-west of the pond, outside wall-3, and an unseen wall runs through the bowl from (1152, 774) to (1177, 808), up to about 10 px outside wall-3. The bowl stays plain floor, as the remark hollows-with-water keeps the line in its place and size. Question for the editor: should the pond reach out over the bowl?",
"applies_to":{"box":[1136,774,1181,817]}}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/handoff.json','a').write('\n')
