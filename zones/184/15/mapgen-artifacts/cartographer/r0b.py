import re, json
p='out/drawing.svg'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
m=re.search(r'(id="floor-1"[^>]* d=")(M576,881.*?L1137,832 )(L1137,784.*?)( L1167,832 [^"]*Z)"',s)
s=s[:m.start()]+m[1]+'M1137,789 '+m[3]+' Z"'+s[m.end():]
s,n=re.subn(r'<g id="west-corridor".*?</g>\n','',s,flags=re.S); assert n==1
rep('d="M1137,832 L1137,784','d="M1137,789 L1137,784')
rep('L1167,800 L1167,832"/>','L1167,800"/>\n<path id="wall-19" class="rm-s-wall_built" data-layer="walls" d="M1137,789 L1167,800"/>')
rep('L1400,1080','L1428,1044 L1400,1080',2)
open(p,'w',encoding='utf-8').write(s)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='west-end']
for e in h:
    if e['id']=='gate-543':
        e['for']=['decorator','reviewer']
        e['applies_to']={'box':[1130,780,1180,810]}
        e['text']="The wall from (1137, 789) to (1167, 800) closes the way at the gate _543 on purpose, as the remarks behind-gate-543-corridor and behind-gate-543-stairs ask. Everything behind it is left out: the bend at I-7, the corridor on row 7, the branch at G-7 and the passage to 184/1 at (1024, 703). No door symbol, steps or label belong there. That svgq reports the door, the passage or the floor there as closed or missing is no mistake. The game map draws the way about 30 px further south, to y 825."
    if e['id']=='stairs-seen':
        e['text']="Floor that climbs, left plain here. Steps show in the bends F-9, H-9 and J-10, in the way from K-6 to K-7, in the short flight at I-8 on the way in to the spiral stairs (x 1088 to 1130, y 1009 to 1039), and round the spiral stairs at H-8. The steps behind the gate _543 are left out with their floor."
    if e['id']=='plain-walls':
        e['text']=e['text'].replace('the short flights at F-7 and I-8 are','the short flight at I-8 is')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
