import json
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
c,r,d="cartographer","reviewer","decorator"
json.dump([
e("rock-arch",[c,r,d],"A natural rock arch stands over the arena, 21 yalms up at its middle near (222,155), with legs to the north-west, west, east and south-east. The trim cuts it away because people fight on the floor under it. There is no game map to say whether it should be drawn.",[188,132,246,190]),
e("arch-leg",[c,r],"The south-east leg of the arch stands on the arena floor. Its shoulder, up to about 7 yalms high, shows as ground and the data counts part of it as floor. It looks like a steep rock face on the sides I saw. Draw a full outline with no floor inside (F-05). The white crescent on its north-west side is the leg cut open, not a hole.",[222,173,240,191]),
e("sealed-ground",[c,r],"The walkable data has long strips of ground here, with straight ends at x 188, y 130 and x 252. They lie sealed under solid rock and are marked as not floor. The trim shows the top and foot of that rock instead on the west and the east; the north strip is blank. The ragged edges at x 190 and x 250, and the straight wall line at x 188 from y 152 to 168, come from the cut. The real edge is the foot of the rock, about y 191 in the west and y 187 in the east.",[172,114,263,192]),
e("giant-plants",[c,r,d],"Four giant plants with broad leaves are removed, three round (317,260) and one at (321,274). Their leaves hid the ground, 3 to 9 yalms above it. The upper pieces P5, P6 and P75 in the brief are these leaves, no bridges: no bar and no dashed walls for them.",[311,254,325,278]),
e("south-east-tunnel",[c,r,d],"A tunnel from (324,295) down to (364,395), its roof cut away: a covered way (E-08). The data puts exit z082 to Attohwa Chasm at (341,367), partway along, and the tunnel floor goes on about 35 map units past it.",[323,293,369,396]),
e("south-west-tunnel",[c,r,d],"A second tunnel, roof cut away, from (183,297) to (156,306). Its far end is open and the model just stops there. The data has no exit for it. The rule for ground that ends with no exit is a wall line (E-01); please check.",[155,295,184,321]),
e("pass-door",[c,r],"The data has a door, _088, across the narrow pass at (267,246). The 3D view shows no gate there, only the open pass. The trim leaves it open.",[260,238,276,254]),
e("black-strokes",[c],"The thin black strokes at (170,238) and (268,246) belong to the ground of the pass, not to walls.",[163,230,277,255]),
e("far-cliffs",[c,r],"The bands far to the north, west and south, and the thin lines round the gully, are the feet of cliffs nobody gets to. The cut took their upper parts.",[30,0,475,440]),
],open('out/handoff.json','w'),indent=1)
