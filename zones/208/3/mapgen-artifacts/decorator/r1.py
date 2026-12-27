import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='cave-rocks-drawn']
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F003","reply":"fixed","text":"Both rock stencils are taken out. The cartographer's closed outlines wall-23 and wall-24 stand for the rocks, with nothing of mine in or over them.","changed":["rock-east","rock-south"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'
s=open(p).read()
s=s.replace("map 208/3 (Quicksand Caves), r0\n\nThere were no findings and no remarks to answer.","map 208/3 (Quicksand Caves), r1\n\n## This round\n- F003, fixed: the two rock stencils in the upper cave are taken out. The cartographer now draws the rocks as closed outlines.\n- The drawing changed at the sand pit, the caved-in side passage and the ways past the exits. The plates and labels still fit, so they stay as they were.")
s=s.replace("- Two rocks standing free in the upper cave, as stencils.\n","")
s=s.replace("- Whether the plates and the rocks are wanted, as the game map has neither. Each can be taken out alone.","- Whether the plates are wanted, as the game map has none.")
s=s.replace("Whether the sinkhole should","Whether the sand pit should")
open(p,'w').write(s)
