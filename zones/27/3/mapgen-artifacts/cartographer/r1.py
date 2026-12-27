import re,json
P='out/drawing.svg'; s=open(P).read()
ids=['ledge-tf20e4','ledge-1','ledge-2','ledge-ta1a7f','ledge-3','ledge-4']
for i in ids:
    s,n=re.subn(rf'(<path id="{i}"[^>]*?) d="([^"Z]*)"/>',r'\1 data-pit="1" d="\2 Z"/>',s); assert n==1,i
open(P,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='channel-west': e['text']="A dry channel sunk 2 yalms, with two short outlets at the east and south wall. Nobody walks in it: all three parts are pits, filled brown by compose, so it gets no water. The brief's water table lists it, but the 3D view shows a bare stone bottom. The slab people walk over between the channel and its outlets is plain floor."
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('round r0','round r1').replace('There were no remarks and no findings.','There were no remarks. F001: fixed. The two channels and their four short outlets are closed lines marked as pits, so they are filled brown and no longer look like the racks. Their shape and the floor between them are as before. Nothing else in the drawing changed.')
r=r.replace('- Channels with a line at each side and no floor in them.','- Channels and their outlets as pits, with no floor in them.')
r=r.replace('- Whether the channels hold water: the brief lists it, the 3D view shows a dark stone bottom.\n','- The brief lists the channels as water; the 3D view shows a bare stone bottom, so they are drawn dry.\n')
open('out/report.md','w').write(r)
json.dump([{"id":"F001","reply":"fixed","text":"The channel and its two outlets in each of the two chambers are now closed along the chamber wall and marked data-pit=\"1\"; compose fills them brown. Shape and the floor between them are unchanged, and the floor stays left out inside.","changed":ids}],open('out/replies.json','w'),indent=1)
