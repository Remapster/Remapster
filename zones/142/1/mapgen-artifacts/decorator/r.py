import re,subprocess,json
s=open('drawing.svg').read();ids=[]
for g in re.findall(r'<g id="([^"]+)".*?</g>',s,re.S):
    b=re.search(r'<g id="%s".*?</g>'%g,s,re.S).group(0)
    for i,d in re.findall(r'<path id="ledge-(\w+)"[^>]* d="([^"]+)"',b):
        assert d.strip().endswith('Z')
        n='rock-long' if i.startswith('t') else 'rock-'+i
        ids.append(n)
        print(subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="{n}" data-layer="decorations" class="rm-f-rock" d="{d}"/>'],capture_output=True,text=True))
json.dump([{"id":"F003","reply":"fixed","text":"Each of the twelve rocks that now has a closed ledge is filled with rm-f-rock, on the same points as its ledge, so the ledge covers the edge of the fill. The wall pillars wall-1, wall-2, wall-4, wall-6 and wall-7 stay without fill.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id']!='rocks-filled']+[{"id":"rocks-filled","for":["reviewer"],"text":"The twelve rocks with a closed ledge (F002) are filled with rm-f-rock, as on map 142/2 (F003). The game map leaves these rocks out. Each fill repeats the points of its ledge: when a ledge moves, its fill has to follow.","applies_to":{"box":[939,748,1521,1169]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read().replace('round r0','round r1')
r=r.replace('No feedback and no findings were open.','Round r1: finding F003 is fixed. The twelve rocks that now have a ledge are filled with `rm-f-rock`; the wall pillars are not. The pond and the labels are unchanged. No feedback was open.')
r=r.replace('Landmarks and decorations: none. The game map draws none besides the rock pillars, which are in the floorplan.','Landmarks: none; the game map draws only the rock pillars, which are in the floorplan. Decorations: the fill of the twelve rocks.')
r=r.rstrip()+'\n- The smallest rocks are about 10 px wide, so between the lines of the ledge little of their fill shows.\n'
open('out/report.md','w').write(r)
