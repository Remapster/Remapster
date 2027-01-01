import json
p='out/handoff.json'; h=json.load(open(p)); out=[]
def sunk(w,corner):
    return ("The four sunken floors of this round hall, 2 to 5 yalms under the walkways, are dry floor, by the remark canal-is-dry: no pond, no pit, no shore line. That remark goes before the brief's table Hollows with water. "
    f"Two gaps in the kerb, at {w}, are open on purpose: they lead from the {corner} corner with the roots down to two of the floors. The other two join these under two walkways, as the faint lines show, so none is an island. A root lies across the gaps, so it is not proven that players get past it. The low kerb across each floor has no line.")
S="The end of the channel, 2 yalms deeper than the rest, before a grating. It is dry floor, by the remark canal-is-dry: no pond and no pit."
for e in h:
    i=e['id']
    if i in('small-water','west-tunnels-tone'): continue
    if i=='sunken-north-west': e['id']='dry-north-west'; e['text']=sunk('(917, 1034) and (906, 1045)','south-east')
    if i=='sunken-south-east': e['id']='dry-south-east'; e['text']=sunk('(1003, 1142) and (1014, 1131)','north-west')
    if i.startswith('sump-'): e['id']='channel-end-'+i[5:]; e['text']=S
    out.append(e)
json.dump(out,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Toraimarai Canal, 169/2, regeneration run, round r0

## This round
- Remark canal-is-dry: done. The eight sunken floors of the two round halls and the five deep ends of the channels are floor again, with no water and no pits. The four kerb gaps are open, and their shore lines are gone. The ledges round the sunken floors are as they were.
- Remark corridor-under-stairs (H-8): already drawn in the last run, looked at again on the preview and left as it is. The corridor turns east and runs on under the stairs as two dashed lines, with no whole line across its mouth.
- Handoffs: sunken-north-west, sunken-south-east and sump-1 to sump-5 are gone. In their place dry-north-west, dry-south-east and channel-end-1 to channel-end-5 say that these places are dry floor. small-water is gone too, as there is no water. west-tunnels-tone is gone, as the west tunnels now have the darker tone (F009).
- No open findings. Nothing else is changed in the drawing.

## Left out or changed on purpose
- The brief's table Hollows with water is not followed anywhere on this map: the remark goes before it.
- The dashed sides of the corridor under the stairs stand 4 px inside the walls of the stairs, as the remark asks; their true place is right under those walls.
- As before: pillars and nooks in the walls, low kerb walls, the 1.2 yalm step between the terraces of the big halls, and the narrow ledges along the deep tunnels.

## Unsure
- Whether players get past the roots at the four kerb gaps.
- The mouth of the corridor has no line at all, so it could be read as a way onto the stairs.
''')
