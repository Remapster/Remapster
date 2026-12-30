import json,re,subprocess
p='out/drawing.svg'; s=open(p).read()
first=subprocess.run(['git','rev-list','--max-parents=0','HEAD'],capture_output=True,text=True).stdout.split()[0]
old=subprocess.run(['git','show',first+':out/drawing.svg'],capture_output=True,text=True,check=True).stdout
el=lambda t,i: re.search(r'<path id="%s" .*?/>\n'%i,t).group(0)
for i in('floor-1','wall-tc6250'): s=s.replace(el(s,i),el(old,i))
for i in('floor-21','wall-97'): s=s.replace(el(s,i),'')
open(p,'w').write(s)
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='outer-rakaznar-gate':
        e['for']=['editor','decorator','reviewer']
        e['text']="Not settled: where the way to Outer Ra'Kaznar leaves the west chamber. mg view (--of zone at 482,1008, yaw 225, height -24) shows a gateway in a built stone front on the south-west side, about (463,1028), and it is probably the way out. In the game its panel did nothing and the walks were stopped there, and the game map draws the chamber closed (F009). So the wall is closed for now, and the exit's name and arrow stay where they are. If an editor confirms the gateway, three things move together: the wall opens from (457,1019) to (470,1036), a short covered way of about 33 px goes south-west from it, and name and arrow start there."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F009","reply":"fixed","text":"The chamber is closed again on its old course: floor-1 and wall-tc6250 are as the last review saw them, and floor-21 and wall-97 are gone. The handoff outer-rakaznar-gate now goes to the editor too, and says what moves together if the gateway is confirmed.","changed":["floor-1","wall-tc6250","floor-21","wall-97"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';t=open(p).read()
a=t.index("- **Ticket, exit to Outer"); b=t.index("- **Ticket, red arrows")
t=t[:a]+"- **Ticket, exit to Outer Ra'Kaznar (#177)**: r0 opened the west chamber at the gateway on its south-west side; r1 closed it again (F009, see above).\n"+t[b:]
a=t.index("- The opening at the gateway"); b=t.index("- The game map leaves the south-east")
t=t[:a]+"- Whether the gateway at about (463,1028) is the way to Outer Ra'Kaznar. An editor has to settle it.\n"+t[b:]
t=t.replace("# Woh Gates, map 273/1\n","""# Woh Gates, map 273/1

## Run of 2026-12-30, r1

- **F009, fixed**: the west chamber is closed again on its old course, and the short way behind the opening is gone. The stone gateway is probably the way out, but that is not settled, and the exit's name and arrow stand elsewhere. The handoff asks an editor.
- Nothing else changed.
""",1)
open(p,'w').write(t)
