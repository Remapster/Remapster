import json
p='out/handoff.json'
H=json.load(open(p))
for e in H:
    if e['id']=='doorway-east-hall':
        e['text']=e['text'].replace("12 px from wall end to wall end.","12 px between the ends of the line. compose draws those ends square, 1.5 px further in, so the free opening on the finished map is 9 px, about x 1147.5 to 1156.5.")
    if e['id']=='ends-at-exits':
        a,b=e['text'].split(" If an editor wants them drawn")
        e['text']=a+" If an editor wants them drawn, the cartographer can add them from these measures."
with open(p,'w') as f:
    json.dump(H,f,indent=2); f.write('\n')
r=open('out/report.md').read()
r=r.replace("from x 1146 to 1158. The line","from x 1146 to 1158. These are the ends of the line, as the remark gives them; with its square ends the free opening on the finished map is 9 px. The line")
open('out/report.md','w').write(r)
