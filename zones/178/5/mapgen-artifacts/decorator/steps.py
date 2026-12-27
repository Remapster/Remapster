import json,re,subprocess
ids=[]
for a,g,x0,k in(('west','west-hall',938,4),('east','east-hall',1110,-4)):
    for n in range(4):
        i=f'stairs.warp-{a}-{n+1}';x=x0+k*n;ids.append(i)
        r=subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="M{x},824 L{x},840"/>'],capture_output=True,text=True);print(r.stdout.strip(),r.stderr[-300:])
json.dump([{"id":"F003","reply":"fixed","text":"Right, and my own report called it smooth too: close 3D views and the height map show steps from about x 936 to 950, mirrored in the east. Drew four rm-s-stair lines across each flight, 4 px apart, 16 px wide: x 938 to 950 in the west, 1110 to 1098 in the east. The first line is 2 px in from the ends of the ledge, so the foot stays open. The uppermost lies just inside the ring, where the last steps are.","changed":ids}],open('out/replies.json','w'),indent=1)
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id']!='ramps-open']
for e in h:
    if e['id']=='warp-platforms-off-centre': e['text']=e['text'].replace('no decor hangs on it.','if the ledges move, the decorator checks the stair lines (stairs.warp-west-1 to -4, stairs.warp-east-1 to -4) against them.')
h.append({"id":"platform-steps","for":["reviewer"],"text":"Known difference from the game map: it draws a line across the foot and the top of the way up to each warp platform. Here the way up has four thin stair lines instead and an open foot (F002, F003). The brief's notes call it a ramp; the 3D view shows steps.","applies_to":{"box":[930,808,1118,858]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=re.sub(r"^# .*?(?=## Drawn)","# Decorator, 178/5, r2\n\nNo remarks. F003 is fixed: the way up to each warp platform has four stair lines. I had taken it for a smooth ramp in r0; seen from close by, it has steps. F002 stays settled: no line closes the foot.\n\n",s,flags=re.S)
s=re.sub(r"- \*\*Landmarks\*\*:.*","- **Stairs**: four lines across the flight up to each warp platform.\n- **Landmarks**: none of mine. The warp platforms are the floorplan's ledges.",s)
s=s.replace("platform's ramp (F002)","platform's steps (F002)")
s=re.sub(r"- Stairs: there are none.*\n","- Other stairs: there are none. The halls' floor sinks gently.\n",s)
open(p,'w').write(s)
