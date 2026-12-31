import re,json
p='out/drawing.svg'; s=open(p).read()
g=re.search(r'<g id="side-tunnels".*?</g>\n',s,re.S); assert g and g[0].count('<path')==10
s=s.replace(g[0],'')
m=re.search(r'<path id="floor-1"[^>]*? d="([^"]*)"',s); d=m[1]
for i in ('ledge-t10658','ledge-t7fd9f','ledge-1','ledge-2'):
    d+=' '+re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%i,s)[1]
s=s.replace(m[1]+'" fill-rule',d+'" fill-rule'); assert d in s
open(p,'w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('closed-') and e['id']!='side-tunnels-closed']
for e in h:
    if e['id']=='exit-ways':
        e['text']=e['text'].replace('compose dashes its sides, as rock lies over it.','compose lets its sides go on solid and fade, as this is a cave (E-02).'); assert 'solid' in e['text']
    if e['id']=='rocks-and-pillars':
        e['text']="No hole or pit is on this map, so no outline has data-hole or data-pit. Six rocks people walk round have a closed outline with bare paper inside, by W-08 of 2026-12-30: the pillars (876,921) and (1127,980), as before, and now also the four low rocks nobody can climb, about 2 yalms high: (1040,744), (1129,930), (1044,1002) and (1239,1043). The floor used to run on inside those four; it is cut out along their lines, so a fill that covers it is no longer needed (see F002). Two pillars, (920,871) and (1064,921), and the hump at (1004,816) are under 10 px across and have no line. The game map draws none of the nine."
h.append({'id':'burrows-gone','for':['decorator','reviewer'],'applies_to':{'box':[934,678,1290,1096]},'text':"The five burrows nobody can enter are taken out, floor and walls (burrows-out, W-07): round (968,700), (1168,824), (1008,950), (1274,956) and (956,1080). The cave wall runs on closed past each. The texture map still shows them; that is no gap in the drawing. Anything the decorator placed in them would now stand on the land outside."})
json.dump(h,open('out/handoff.json','w'),indent=1)
