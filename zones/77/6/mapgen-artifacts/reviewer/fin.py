import json
p='out/review-delta.json'; d=json.load(open(p))
ends=open('scratch/ends.txt').read().split()
d['summary']="The map can be used as it is: all 46 pieces join, every one of the 15 doors is open, the closed walls and partitions agree with the 3D view, and nothing is drawn that is not there. Two blemishes are left: the round pillars of five rooms are missing though the same pillars are drawn in the halls, and the free ends of the partition walls are cut off square."
d['new']=[
{"role":"decorator","cell":"I-5/b2","box":[1083,603,1157,677],"ids":[],"severity":"low","category":"missing",
"title":"The four round pillars of five rooms are not drawn",
"text":"Five rooms have four free-standing round pillars from floor to ceiling that people walk round, and the map shows them as empty: G-3, I-5, L-8, I-11 and G-13. In the height map each is a ring about 9 px across, as large as the hall pillars that are drawn (pillar-e-5-nw-1 and its like), and mg view shows full pillars (from 1120,640 at yaw 45, and from 864,384 at yaw 45). One kind of thing should be drawn one way (Z-01), and the pillars would tell these rooms from the empty ones. Right would be the circle of the hall pillars, paper inside, without a base, at about: G-3 (835,355), (893,355), (835,413), (893,413); I-5 (1091,611), (1149,611), (1091,669), (1149,669); L-8 (1475,995), (1533,995), (1475,1053), (1533,1053); I-11 (1091,1379), (1149,1379), (1091,1437), (1149,1437); G-13 (835,1635), (893,1635), (835,1693), (893,1693). The other rooms without a partition (F-3, H-3, J-6, E-7, F-8, G-8, E-9, J-10, F-13, H-13) have no such pillars. Also in: G-3, L-8, I-11, G-13."},
{"role":"compose","cell":"G-5/b2","box":[832,580,896,672],"ids":ends,"severity":"low","category":"design",
"title":"The free ends of the partition walls are cut off square",
"text":"The three-sided partitions and their middle walls end in the open at full width with a square cut, seen at zoom 8 at (835,611), (893,611) and (864,640). W-10 asks for a taper there, for a short built wall over a shorter stretch and down to half its width. The lines in drawing.svg are plain, as they should be, so the taper is compose's. The walls and the places of their ends are right. Also in: I-6, G-7, E-8, K-8, G-9, I-10, G-11."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
