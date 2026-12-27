import re,json,subprocess
s=open('out/drawing.svg').read()
ms=[m for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="M([^"]*)"',s) if re.search(r'(^|L)1206,1076( |$)',m[2]) and 'ledge' in m[1]]
print([(m[1],m[2]) for m in ms]);m=ms[0];I=m[1];p=m[2]
new='1198,1055 L1201,1062 L1205,1068 L1205,1074'
p=new+' L'+p if p.startswith('1206,1076') else p+' L'+' L'.join(reversed(new.split(' L')))
s=s[:m.start(2)]+p+s[m.end(2):]
m=re.search(r'id="ledge-t6b216.1"[^>]*? d="M([^"]*)"',s);assert m[1].endswith('724,1112')
s=s[:m.end(1)]+' L719,1109 L712,1107 L707,1104 L701,1101'+s[m.end(1):]
m=re.search(r'<path id="ledge-52"[^>]*/>\n',s)
s=s[:m.end()]+'<path id="ledge-164" class="rm-s-wall" data-layer="walls" d="M1407,1101 L1410,1107 L1413,1110"/>\n'+s[m.end():]
open('out/drawing.svg','w').write(s)
subprocess.run(['./mg','compose','65/1','--preview'],check=True,stdout=subprocess.DEVNULL)
H=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('shelf-')]
for e in H:
    if e['id'].startswith('creek') or e['id']=='pond-f7':
        e['text']=e['text'].replace(' It needs water and its edge',' Where high ground falls straight into it there is a ledge now; elsewhere it needs its edge, and all of it needs water')
json.dump(H,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
r=subprocess.run(['./mgpy','svgq.py','reach'],capture_output=True,text=True).stdout;n=0
for m in re.finditer(r'  island ([\d.]+) yalm² at (\S+), box ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',r):
    n+=1;b=[int(float(v)) for v in m.groups()[2:]];b=[b[0]-1,b[1]-1,b[2]+2,b[3]+2];w=b[2]-b[0];h=b[3]-b[1]
    c=((b[0]+b[2])/2,(b[1]+b[3])/2);t=None
    if 1400<c[0]<1420 and 1070<c[1]<1130: t='The terrace or shelf by the tunnel mouth on the east side of this court. It has drops all round; people get on it only by dropping from above, if at all.'
    elif 1350<c[0]<1406 and c[1]<1062: t='The terrace along the north wall of this court. It is cut off by the tunnel mouth in the west and the creek in the east, and nothing leads up to it.'
    elif 1072<c[0]<1092 and 920<c[1]<930 and b[1]>912: t='The southwest corner of this court stands above everything round it. The pictures show no plank to it, only leaves over the spot, so I found no way up; people can only drop off it.'
    elif 1106<b[0]<1110 and b[1]>920 and b[3]<946: t='A terrace strip above the court floor, with a drop on every side. Nothing leads up to it.'
    else: t='A shelf at a corner of the court, halfway between the high corner and the court floor. People drop onto it from above and off it below; nothing leads up. No mistake.'
    print(n,m[2],b,t[:48]);H.append({"id":f"shelf-{n}","for":["decorator","reviewer"],"text":t,"applies_to":{"box":b},"meant":True})
H.append({"id":"passages-g6","for":["decorator","reviewer"],"text":"The chamber behind door _1t1 has a tunnel west and one east, both open now: the data is cut there. The brief's table of passages does not list them; only the marker map_d says that the way changes to another map. I do not know which map each leads to, so a label needs checking first.","applies_to":{"box":[828,716,964,756]}})
H.append({"id":"mound-shelves","for":["reviewer"],"text":"The low shelves on the sides of the two mounds (I-8 and K-9) are about 5 px wide. Only their outer edge has a line; the step above it, 3 to 4 yalm, is left out, as two lines would run together.","applies_to":{"box":[1128,1028,1180,1052]}})
json.dump(H,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
R=[("F001","fixed","Both tunnels are open and about 13 px wide up to x 864 and x 928, with a short way beyond as context floor. wall-38 is now in three parts.",["wall-38","wall-104","wall-105","floor-1","floor-32","floor-33"]),
("F002","fixed","A ledge now runs from (1113, 928) down to wall-58 at (1107, 939).",["ledge-160"]),
("F003","fixed","One line now goes round the corner, open in the east at (1164, 881). ledge-45 is part of ledge-30.",["ledge-30"]),
("F004","fixed","All the edges you name have their ledge, joined to the line that stopped there. The bank of the mound at I-8 goes on under the footbridge as a hidden line. At F-9 both ledges end at the sides of the plank, which stays an opening. I looked for more of the same and found three: the bank at I-8 from (1206, 1076) up to (1198, 1055), the bank at F-9 from (724, 1112) to (701, 1101), and the step between the east terrace and the tunnel mouth at K-9, 3.7 yalm (ledge-164).",["ledge-13","ledge-52","ledge-155.1","ledge-155.4","ledge-t6b216.1","ledge-64","ledge-154.1","ledge-154.2","ledge-162","ledge-163","ledge-78","ledge-164",I]),
("F006","fixed","A ledge now runs from ledge-79.1 at (665, 1056) up to wall-89 at (661, 1047).",["ledge-161"])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in R],open('out/replies.json','w'),indent=1,ensure_ascii=False)
t=open('out/report.md').read()
t=t.replace('# Report: 65/1, r0\n\nFirst round: no remarks and no findings to answer.','# Report: 65/1, r1\n\n## This round\n'+''.join(f"- {a}, {b}: {c}\n" for a,b,c,_ in R)+'\nThe ledges beside the water were missing because my search for drops had skipped a band along the water. I went over the whole map again for drops without a line.\n\nWith these ledges, some terraces at I-7 and K-9 have drops all round and no way up. The handoff names them.')
t=t.replace('Five exits and four passages, open','Five exits and six passages, open').replace('## Unsure\n','## Unsure\n- The two tunnels at G-6: which map each leads to. The brief does not list them.\n- The shelves on the two mounds have a line on their outer edge only.\n').replace('The edges of the water are the decorator\'s.','Where high ground falls into it I drew a ledge; the other edges are the decorator\'s.')
open('out/report.md','w').write(t)
