import json,re
p='out/drawing.svg'; s=open(p).read()
d="M1008,1195 L1005,1200 L1006,1204 L1009,1206 L1013,1205 L1015,1200 L1013,1195 Z"
assert 'wall-20' not in s
s,n=re.subn(r'(<path id="floor-1"[^>]* d="[^"]*)"',lambda m:m[1]+' '+d+'"',s); assert n==1
s,n=re.subn(r'(<path id="wall-t70ab0"[^>]*/>\n)',lambda m:m[1]+f'<path id="wall-20" class="rm-s-wall" data-layer="walls" d="{d}"/>\n',s); assert n==1
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='rock-columns':
        e['text']=("The big chambers hold rock columns from floor to roof. Only the largest, in the junction at (1010, 1201), about 10 by 13 px, is drawn: wall-20, a closed wall line with bare paper inside (W-08); it is rock, no hole. The others are at most about 10 by 8 or 8 by 10 px, for example at (905, 784), (880, 811), (1264, 995), (1464, 1124), (1507, 1064), (1270, 1241), and stay out on purpose, as on the game map: plain floor.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F003","reply":"fixed","text":"The free rock at (1010, 1201) has one closed rm-s-wall outline, wall-20, 10 by 11 px, and the floor is taken out inside, with no data-hole mark. Its south end is drawn at y 1206, about 1.5 px short of the data's 1207.6, so that it stays clear of wall-t70ab0; that wall is not moved. The handoff rock-columns now has the right sizes and names this rock. The other columns stay out, as you say.","changed":["wall-20","floor-1"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
r=r.replace("# Sih Gates, map 268/1, round r0 of the regeneration","# Sih Gates, map 268/1, regeneration, rounds r0 and r1")
r=r.replace("There were no findings. Nothing else in the drawing changed.","**The finding of r1**\n- F003: fixed. The free rock in the junction at H-9, (1010, 1201), has a closed outline with bare paper inside. Its south end is drawn about 1.5 px short, to stay clear of the wall south of it.\n\nNothing else in the drawing changed.")
a=r.index("- The rock columns"); b=r.index("\n",a)
r=r[:a]+"- The other rock columns stay out. The largest are about 10 by 8 or 8 by 10 px, just under or at the size from which the style guide draws free rocks in a cave (about 10 px, W-08). The report of r0 gave all columns as 6 to 8 px, which was wrong."+r[b:]
open(p,'w').write(r)
