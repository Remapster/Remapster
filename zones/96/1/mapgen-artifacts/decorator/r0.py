import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='west-valley-towers-drawn':
        e['text']=("Three round towers are drawn as landmarks from the pictures and the 3D view; the game map does not show them. "
        "The two wall walks between them are left out on purpose, for west-valley-open: they are bridges high above the ground, and the valley is open under them. "
        "The outer two towers stand on the valley's walls, so decor-check lists them as fills on a wall. Their lines have full strength like the walls of the valley, which counts as reachable since F002.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
i=s.index('- **F001**'); j=s.index('## Drawn')
s=s[:i]+"""- **west-valley-open**: done. The two wall walks between the three round towers in the western valley are taken out; the towers stay as they were. The 3D view shows the walks as bridges between the towers, with open ground below. On the preview the valley is open from the shore to the tunnel in the east.
- Nothing else in the decor or the labels changed in this round. The moved tunnel mouth at F-9 touches nothing of the decor.
- No findings are open for the decorator.

"""+s[j:]
s=s.replace('round r1','round r0 (regeneration ticket)',1)
s=s.replace('the three towers with their wall walks across the west valley','the three round towers in the west valley, without their wall walks')
k=s.index('- The towers in the west valley follow'); s=s[:k]+s[s.index('\n',k)+1:]
open(p,'w').write(s)
