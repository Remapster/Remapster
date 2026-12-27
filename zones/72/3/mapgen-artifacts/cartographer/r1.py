import json, re
p="out/drawing.svg"; s=open(p,encoding="utf-8").read()
h=" M996,1130 L999,1128 L999,1125 L996,1123 L993,1125 L993,1128 Z M1052,1130 L1055,1128 L1055,1125 L1052,1123 L1049,1125 L1049,1128 Z"
s,n=re.subn(r'(<path id="floor-10"[^>]* d="[^"]*Z)(")', lambda m:m[1]+h+m[2], s); assert n==1
open(p,"w",encoding="utf-8").write(s)
p="out/handoff.json"; d=json.load(open(p,encoding="utf-8"))
for e in d:
    if e["id"]=="columns-and-basins":
        e["text"]="Not drawn by the cartographer, floor runs on under them: the round columns of the chambers and corridors, the four low three-cornered bases in the hall, and the basins at (982, 1098), (1066, 1098) and (1024, 1124). The game map shows none of them."
d.append({"id":"terrace-columns","for":["decorator","reviewer"],"text":"The two small closed outlines on the terrace are thick round columns, solid and with no floor inside. They are no holes and get no mark (F005). The one-way arrow must stay clear of them.","applies_to":{"box":[991,1121,1057,1132]}})
open(p,"w",encoding="utf-8").write(json.dumps(d,indent=1)+"\n")
json.dump([{"id":"F005","reply":"fixed","text":"Both columns are drawn as small closed built outlines from the traced lines, at (996, 1126) and (1052, 1126), and the terrace floor is left out inside them.","changed":["wall-t22a7d","wall-t64252","floor-10"]}],open("out/replies.json","w"),indent=1)
p="out/report.md"; r=open(p,encoding="utf-8").read()
r,n=re.subn(r"- The two columns on the terrace are[^\n]*\n","",r); assert n==1
r=r.replace("- Columns, low bases","- The other columns, low bases")
r+="\n## Round r1\n- F005, fixed: the two columns on the terrace are drawn as small closed walls (wall-t22a7d, wall-t64252), with no floor inside. Nothing else changed.\n"
open(p,"w",encoding="utf-8").write(r)
