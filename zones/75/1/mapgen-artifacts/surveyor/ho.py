import json
H=[]
def a(i,f,t,b): H.append({"id":i,"for":f,"text":t,"applies_to":{"box":b}})
C=["cartographer","reviewer"]
for n,(x,y) in {"north":(256,224),"north-west":(208,240),"north-east":(304,240)}.items():
    a("cross-wall-"+n,C,f"In the {n} chamber a low cross of two walls, about 5 to 8 yalms high and between columns, stands on the floor round ({x}, {y}): one from x {x-3.2:.1f} to {x+3.2:.1f} at y {y}, one from y {y-3.2:.1f} to {y+3.2:.1f} at x {x}. People walk round it. The picture hardly shows it and the wall preview shows no line for it; the game map does not draw it.",[x-3.5,y-3.5,x+3.5,y+3.5])
a("sealed-doors",C,"Four false doors (mesh ar_dr_dummy_h) with nothing behind them on this map, at (256, 312), (216, 320), (296, 320), (224, 248) and (288, 248). The game map has a closed wall there: draw no opening.".replace("Four","Five"),[215,247,297,321])
a("pillars",C,"The small loops in the preview at (192, 288), (224, 288), (288, 288), (320, 288), (232, 219.6), (232, 228.4), (280, 219.6), (280, 228.4) and (256, 272) are single round pillars about 1.4 map units wide.",[191,218,321,289])
a("hall-platforms",C,"The four rounded shapes in the great hall are low plinths, 0.5 to 1.5 yalms high, with columns on them. The game map leaves them out.",[248,264,264,280])
a("teleporter",["cartographer","decorator","reviewer"],"The teal disc is the teleporter on a base 1 yalm high; four posts, 4 yalms high, stand round it at its corners.",[252,300,260,308])
a("ceilings-removed",["reviewer"],"The trim removes only ceilings and the upper parts of walls and columns over 3 yalms above the floor. No shape the game map draws is removed. The pieces P1 to P34 and the rest of L1 and L2 in the brief are wall cornices, capitals, corridor ceilings and lintels, not bridges: draw nothing for them.",[184,208,328,361])
json.dump(H,open('out/handoff.json','w'),indent=1)
# cartographer needs the last point too
H[-1]["for"]=C; json.dump(H,open('out/handoff.json','w'),indent=1)
