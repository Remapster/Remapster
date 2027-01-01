import re,json
p='out/drawing.svg'; s=open(p).read()
for i in range(101,108):
    m=re.search(r'<path id="wall-%d"[^>]* d="([^"]+)"/>\n'%i,s); d=m.group(1)
    assert s.count(' '+d)==1, i
    s=s.replace(m.group(0),'').replace(' '+d,'')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='tree-trunks':
        e['text']="The seven big tree trunks on the arena floors, at 759,1024; 771,961; 902,1091; 1013,1154; 1089,1143; 1223,1018; 1201,1061, have no outline on purpose (ticket-2026-12-31, F005): the floor runs on under the trees tree-1 to tree-7, which alone show the spots. The trees stay as they are."
    if e['id']=='passages-open':
        e['text']="The game map closes the ways at 928,898 (to 66/3) and 1281,864 (to 66/4). Both are drawn open, with a short way past them, because the brief lists passages there. The sides of the way to 66/3 are solid (data-covered no, found so on master), those of the way to 66/4 dashed; see the question in the answer to F003. In 3D each ends at a wooden gate, under rock. The brief lists 66/4 twice (door and stairs), but it is one way."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
