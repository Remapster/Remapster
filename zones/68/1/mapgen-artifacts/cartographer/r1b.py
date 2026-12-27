import re,json
f='out/drawing.svg';s=open(f).read()
n=re.sub(r'(id="wall-1"[^>]*d="M)714,1059',r'\g<1>716,1059',s);assert n!=s;open(f,'w').write(n)
h={e['id']:e for e in json.load(open('out/handoff.json'))}
B=lambda *b:{"box":list(b)}
DR=["decorator","reviewer"]
def put(i,fo,t,a,**k): h[i]={"id":i,"for":fo,"text":t,"applies_to":a,**k}
h['west-pond']['text']="The pond has its rock wall in the north and the thin water edge toward the floor in the south, and no floor in it. The water fill goes up to both."
put('great-cave-clutter',DR,"The six large pillars are drawn as small closed outlines with no floor inside, wall-2 to wall-7. The thin broken pillars of about 4 px, the fallen trunks and the shallow hollows have no lines: they are small, and the report of drops names them.",B(925,1044,1128,1196))
put('bank-ledge',DR,"ledge-1 is the steep edge of the raised bank, 1.5 to 2 yalm. Its north-west end is open on purpose: there the bank runs out into a gentle slope, and people walk up it from the west. So it needs no red arrow.",B(975,1095,1014,1155))
put('east-terrace',DR,"The low terrace in the north of the east cave has no ledge. Its front drops 1.5 yalm in one go only at its west and east ends, each about 10 px long; between them it goes down in two steps of about 0.75 yalm that people walk up. The note of r0 gave 1.1 yalm for the ends, which was too low.",B(1298,1040,1336,1068))
del h['height-tone']
put('one-way-sills',DR,"Three sills between the halls work one way, 1.5 yalm in one step: from the great cave into the west chamber (ledge-t86552), from the north-east chamber into the north cave (ledge-t329bf), from the south-east cave into the north-east chamber (ledge-tb9dca). People drop to the north-west at each. The surveyor's note spurs-at-mouths calls these lines stray and the mouths open; that is wrong.",B(905,975,1190,1065))
put('east-exit-one-way',DR,"svgq.py reach finds the exit z1wk not reachable from z1wm. That is right for walking alone: the north-east chamber is entered from the south-east cave by a drop, and left by a drop into the north cave or by the exit. So the way round is great cave, ramp, south-east cave, drop, north-east chamber, exit.",B(1105,900,1290,1062),meant=True)
put('spurs-are-sills',["surveyor"],"The three spurs of spurs-at-mouths are real drops: at (919, 1054), (1111, 989) and (1175, 1053) the height goes from 25.3 to 26.8 yalm, or -2.7 to -1.2, in one step.",B(905,975,1190,1065))
json.dump(list(h.values()),open('out/handoff.json','w'),indent=1)
P=[f'wall-{i}' for i in range(2,8)]
r=[
("F004","fixed","You are right; I had taken the three lines for strays. Each sill is one step of 1.5 yalm, over the climb of 1.0. All three now have a ledge from wall to wall on their traced lines, drawn on to the corner. The exit z1wk can now be reached from the other exit only by a drop; the handoff east-exit-one-way says so.",["ledge-t86552","ledge-t329bf","ledge-tb9dca"]),
("F006","fixed","The six pillars are closed rm-s-wall outlines, 9 px wide, on the rings of the height map, with the floor taken out. The thin posts stay out.",P+["floor-1"]),
("F003","fixed","The same six pillars as in F006, drawn once: closed outlines with no floor inside. My handoff great-cave-clutter was wrong to call them small and is corrected.",P+["floor-1"]),
("F007","fixed","The outer edge of the bank drops 1.5 to 2 yalm within about 1 yalm, more than the 1.1 I gave in r0. It has one line from the wall near (992, 1151) round to (981, 1102). There it ends in the open, because the bank runs out into a gentle slope where people walk up.",["ledge-1"]),
("F008","fixed","The pond's edge toward the floor is now rm-s-water_edge, and the cave wall behind the pond stays. Its west end moved 2 px so that it does not poke through the cave wall.",["wall-1"]),
]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in r],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("# Aydeewa Subterrane, map 68/1, r1\n\n## Findings\n\n"+''.join(f"- **{a}**, {b}: {c}\n" for a,b,c,d in r)+"\n## Moved or left out on purpose, and what later roles must know\n\n"+''.join(f"- **{e['id']}**: {e['text']}\n" for e in h.values())+"""
## Unsure

- Whether the two steep ends of the terrace in the east cave (1.5 yalm, about 10 px each) should have short ledges. In r0 one looked like a stray hook.
- Whether the way past the east exit should go on to the marker zone_2 at (1333, 916). The game map stops before it.
- Whether the basin in the platform is water, a pit or plain floor.
""")
