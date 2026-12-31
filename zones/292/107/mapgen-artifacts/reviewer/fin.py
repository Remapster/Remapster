import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena is right and easy to read: one closed floor with grass inside and paving round it, sixteen plinths at their places, and each pillar, broken pillar and stump as the 3D view shows it. No wall is open, loose or across a way. One small fault is left: the slabs outside the rim, which nobody can reach, have lines as strong as the arena's."
ids=["wall-"+x for x in "t36b0b t101ff td82af t89177 t511e1 td7cc3 ta5868 tf158f tae2ac t36524 t41330 tcf19e td088b t20acf tca5d9 tc333f".split()]
svg=open('drawing.svg').read()
assert len(ids)==16 and all('id="%s"'%i in svg for i in ids)
d['new']=[{"role":"cartographer","cell":"G-3/b2","box":[852,321,928,396],"ids":ids,"severity":"low","category":"design",
"title":"The sixteen slabs outside the rim have full lines, though nobody can reach them",
"text":"Behind each plinth's block lies a slab with floor colour and a full-strength outline, here floor-11 with wall-t36b0b. It is as high as the arena floor (-5.25), but the rim and the block close it off, and reachable.geojson leaves it out. On the map it looks like a small room of the arena. It is cut off and not raised, so F-05 does not make it bare paper; F-03 asks for floor as it is and lines at half opacity. Right: data-unreached=\"1\" on the sixteen outer outlines named in ids, and on nothing else. The blocks (such as wall-t3acb7), with the line between block and slab, and the rim walls keep their full strength, as people walk up to them. Also in: E-3, E-4, C-5, D-5, C-7, C-9, C-11, D-11, E-12, E-13, G-13, I-13, K-12, K-13, L-11, M-11, M-9, M-7, L-5, M-5, K-3, K-4, I-3."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
