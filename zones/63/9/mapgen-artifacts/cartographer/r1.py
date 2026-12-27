import json
s=open('scratch/build.py').read()
s=s.replace("CTX=[","""POOL=[ # id, area, points: lava pools, closed, no mark
('pool-g6','northwest-tunnels','926,720 930,724 934,731 932,738 922,739 918,736 918,730 920,724'),
('pool-e7','west-tunnels','677,922 682,924 688,929 684,935 677,939 671,937 669,932 671,925'),
('pool-e8','west-tunnels','668,1046 674,1048 673,1060 668,1062 663,1061 657,1055 657,1052 661,1048'),
('pool-g10','southwest-tunnels','924,1237 929,1239 931,1243 930,1251 924,1254 916,1251 912,1246 916,1240'),
('pool-j7','northeast-tunnel','1243,858 1250,861 1250,873 1244,874 1236,872 1232,866 1236,861'),
]
PIT+=POOL
CTX=[""",1)
s=s.replace("(928,735),","").replace("(1110,1147)","(1110,1138)")
s=s.replace("""data-layer="walls" data-pit="1" d="%s Z"/>'%(k+1,""","""data-layer="walls"%s d="%s Z"/>'%(k+1,' data-pit="1"' if a=='chasm' else '',""")
s=s.replace("""data-layer="context" d="%s Z"/>'%(n,""","""data-layer="context"%s d="%s Z"/>'%(n,' data-covered="no"' if n in(6,7) else '',""")
s=s.replace("open('drawing.svg')","open('previous/r0/drawing.svg' if 0 else 'scratch/head.svg')")
open('scratch/build.py','w').write(s)
t=open('out/drawing.svg').read(); open('scratch/head.svg','w').write(t[:t.index('<g id="chasm"')]+'</svg>')
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='small-pools': e['text']="The five small chambers each have a lava pool, now drawn as one closed line, wall-9 to wall-13, with the floor cut out inside and no pit mark. Each needs lava in ochre (rm-f-canopy) up to its line. The game map shows plain floor there: a known difference, made so that all maps of the zone draw these pools alike."
    if e['id']=='southeast-pools': e['text']="The two pools in the south-east chamber, wall-7 and wall-8, are lava pools like the five small ones: the floor is cut out, they have no pit mark any more, and need lava in ochre (rm-f-canopy) up to the line. The narrow way between them is the only way across. The dark arms north and south of them are roofs of lava tunnels and are left out."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"Each of the five pools is one closed rm-s-wall along its rim, taken from the texture, with the floor cut out inside and no pit or hole mark. A way past each stays open; the wide side is opposite the tunnel's inner corner. The surveyor notes an invisible surface that lets people walk over these pools; I followed the finding, for one drawing in the zone.","changed":["wall-9","wall-10","wall-11","wall-12","wall-13","floor-1"]},
{"id":"F005","reply":"fixed","text":"data-pit is off both outlines; the lines and the cut floor are as before. The six outlines of the gorge keep it.","changed":["wall-7","wall-8"]},
{"id":"F002","reply":"fixed","text":"data-covered=\"no\" is set on both floors, so all six passages have solid sides.","changed":["floor-6","floor-7"]},
{"id":"F007","reply":"fixed","text":"Done together with F002: data-covered=\"no\" on both floors.","changed":["floor-6","floor-7"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0\n\nThere was no feedback and there were no findings.","rounds r0 and r1\n\n## Round r1\n- F003: the five small lava pools are drawn as closed lines, the floor cut out inside. The decorator adds the lava.\n- F005: the two south-east pools no longer have the pit mark.\n- F002 and F007: all six passages have solid sides.\n- Unsure: people can walk over the five small pools, and the game map shows plain floor there. They are drawn as holes with lava for one look in the zone.\n\nThe rest below is from r0, corrected where r1 changed it.")
r=r.replace("- The two pools of the south-east chamber as pits.","- The two pools of the south-east chamber and the five small pools as lava pools, without a pit mark.").replace("lava squares, the rims of the five small pools, the arms","lava squares, the arms")
i=r.index("- compose dashes"); r=r[:i]
i=r.index("- `measure drops`"); j=r.index("\n",i); r=r[:i]+"- `measure drops`: @@"+r[j:]
open('out/report.md','w').write(r)
