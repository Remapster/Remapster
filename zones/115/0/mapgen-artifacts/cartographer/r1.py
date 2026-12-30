import json
p='out/drawing.svg'; s=open(p).read()
a='d="M846,686 L837,689 L816,684'; assert s.count(a)==1
open(p,'w').write(s.replace(a,'d="M851,679 L850,686 L847,688 L837,688 L816,684'))
json.dump([{"id":"F005","reply":"fixed","text":"ledge-t4bed4 now runs along the face at y 688, turns north at (850, 686) and ends in the open at (851, 679), where the height map shows the drop running out into a slope. The slope east of it, up to wall-4, stays open.","changed":["ledge-t4bed4"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
r=r.replace("round r0 (regeneration ticket)\n\nThere were no findings. The rest","round r1 (regeneration ticket)\n\nThe rest")
r=r.replace("## What the checks","## The finding of round r1\n\n- **F005**: fixed. The ledge of the northwest terrace (ledge-t4bed4) follows its rock face to the end, at (851, 679). The slope east of it stays open.\n\n## What the checks",1)
open(p,'w').write(r)
