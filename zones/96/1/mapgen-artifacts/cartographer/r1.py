import sys,json,re
F,W1,W2=sys.argv[1:4]
p='out/drawing.svg'; s=open(p).read()
assert s.count(' data-unreached="1"')==2; s=s.replace(' data-unreached="1"','')
s,n=re.subn(r'(<path id="floor-29"[^>]* d=")[^"]+"',r'\1M736,1165 L768,1165 L768,1171 L736,1171 Z"',s); assert n==1
new=f'''<path id="{F}" class="rm-f-paper" data-layer="floor-L0" d="M705,1159 L709,1164 L718,1165 L736,1165 L736,1171 L716,1170 L704,1168 L698,1162 L699,1154 Z"/>
<path id="{W1}" class="rm-s-trail" data-layer="walls" d="M705,1159 L709,1164 L718,1165 L736,1165"/>
<path id="{W2}" class="rm-s-trail" data-layer="walls" d="M736,1171 L716,1170 L704,1168 L698,1162 L699,1154"/>
'''
i=s.index('<g id="tunnels"'); j=s.index('</g>',i); s=s[:j]+new+s[j:]; open(p,'w').write(s)
H=json.load(open('out/handoff.json'))
for h in H:
    if h['id']=='west-valley':
        h['text']="People reach this valley through the tunnel from map 96/2 (door _2op there), so its lines are at full strength (F002). The walkable data of this map alone has no floor here, which is why reach may report it as an island. The first bend of the tunnel, near (700,1163), is hidden by rock in the pictures and drawn by estimate."
    if h['id']=='west-valley-towers':
        h['text']+=" The valley counts as reachable now, so the towers need no paler lines (F001 rests on the old state)."; h['for']=["decorator","reviewer"]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"data-unreached is off both walls, so the western valley has full-strength lines like the other canyons. I found nothing in the data that stops people in the tunnel: this map's walkable floor lacks the valley, but floor of both maps meets at (736, 1168). With this, F001 (paler towers) no longer applies.","changed":["wall-64","wall-65"]},
{"id":"F003","reply":"fixed","text":f"The tunnel up to x = 736 is now paper floor on floor-L0 with two trail sides, as the other six. floor-29 on context is only the way past, from 736 to 768. The mouth on the field stays open.","changed":["floor-29",F,W1,W2]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("- The western valley has paler lines, as no path in the data reaches it.\n","- The western valley is drawn like the other canyons: people reach it through the tunnel from map 96/2.\n")
r=r.replace("six to map 96/2,","seven to map 96/2 (one from the western valley),")
a=r.index("- Whether door _2op"); b=r.index("- Whether the gates"); r=r[:a]+r[b:]
r=r.replace("cartographer, r0\n\nThere were no remarks and no findings.","cartographer, r1\n\nThere were no remarks.\n\n## Findings in r1\n\n- F002: fixed. The western valley's walls have full strength.\n- F003: fixed. The western tunnel is drawn like the six others.")
open('out/report.md','w').write(r)
