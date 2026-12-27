p='out/drawing.svg'; s=open(p).read()
for o,n in (('984,975 L983,948 L979,941','984,975 L986,960 L985,947 L979,941'),('L1002,946 L1000,980','L1002,942 L998,948 L998,968 L1000,980')):
    assert s.count(o)==2,o; s=s.replace(o,n)
open(p,'w').write(s)
p='out/handoff.json'; t=open(p).read(); o="North of them the bank slopes down with no step over 1 yalm, so the lines end in the open on purpose."
assert o in t
open(p,'w').write(t.replace(o,"North of them the bank mostly slopes down, with one step of 1.2 yalm at (941, 892), 5 px from the wall, that has no line. So the lines end in the open on purpose."))
p='out/report.md'; t=open(p).read()
for o,n in (("follow the picture more closely.","follow the picture more closely. In the central cave's passage, y 942 to 975, both walls moved in by 2 to 4 px, to the foot of the rock: the strips behind them are rock, over 5 yalms above the floor."),
 ("the rock at (931, 851), and the feet of the walls.","the rock at (931, 851), rock along the walls, and one step of 1.2 yalm at (941, 892), 5 px from the wall, where a line would run into it.")):
    assert o in t; t=t.replace(o,n)
open(p,'w').write(t)
