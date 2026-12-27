import json
Z=[202,186,412,336]
def c(box,h,why): return {"op":"cut","h":h,"box":box,"why":why}
def ops():
    return [
     {"op":"cut","above":3,"box":Z,"why":"the ceilings of the tunnels and the rock blocks (back_*) over the ways of Zaralda Island"},
     {"op":"cut","above":3,"box":[345,160,412,186],"why":"the rock over the tunnel and the canyon in the north-east"},
     {"op":"keep","ids":["0:%d"%i for i in range(2450,2463)],"why":"the volcano of Zaralda Island: it stands north of the floor and hides none, and the game map draws it"},
     {"op":"keep","names":["mag_chip07","mag_chip09","mag_chip10"],"box":Z,"why":"the coast rock between the canyons and the sea, one surface with no way under it: the game map draws this land"},
     {"op":"keep","names":["mag_chip08"],"box":[200,270,216,312],"why":"the rock of the islet, which reaches into the box of the first cut"},
     {"op":"drop","ids":["0:%d"%i for i in list(range(2446,2450))+list(range(2463,2473))],"why":"the volcano of Vozold Island: the tunnels between its two canyons run under it"},
     c([97,256,112,272],31,"Vozold: rock over the way from the south canyon up to the tunnel, floor 23"),
     c([96,250.8,101.3,256],24,"Vozold: ceiling of the tunnel's south end, floor 16 to 24"),
     c([90,232,104,253.2],18,"Vozold: ceiling of the west tunnel, floor 13 to 17"),
     c([112,224.6,133.5,232],18,"Vozold: ceiling of the round chamber on the north branch, floor 13 to 17"),
     c([98.5,216,102.1,224],14,"Vozold: ceiling of the tunnel's north end, floor 5 to 13"),
     c([90.8,226.8,96,232],14,"Vozold: ceiling of the bend, floor 6 to 14"),
     c([104,234.8,109.3,240],14,"Vozold: ceiling of the bend, floor 6 to 14"),
     c([96,224,104,229.3],8.5,"Vozold: ceiling of the fork, floor 4 to 6"),
     c([104,224,112,232],14,"Vozold: ceiling of the rise from the fork to the round chamber, floor 6 to 14"),
     c([106.5,240,125.3,247.5],8.5,"Vozold: ceiling of the round chamber on the south branch, floor 4 to 6"),
     c([128,296,136,317.3],8.5,"Vozold: ceiling of the south tunnel, floor 3 to 7"),
     c([130.8,290.8,136,296],4,"Vozold: ceiling of the bend, floor -4 to 4"),
     c([136,290.5,144,294.1],-6,"Vozold: ceiling of the tunnel to Halvung, floor -15 to -6"),
     c([144,290,150,293.5],-11,"Vozold: rock, sea and ceiling over the tunnel to Halvung, up to its zone line, floor -17 to -14"),
     c([146.7,200,152,205.3],10,"Vozold: ceiling of the north-east tunnel, floor 5 to 8"),
     c([145.9,194,149.5,200],6,"Vozold: rock and ceiling over the north-east tunnel to Halvung, floor -3 to 6"),
     c([194.5,296,198.1,304],6,"the islet: ceiling of its tunnel to Halvung, floor -3 to 6")]
low=[{"op":"drop","ids":["0:2522","0:2523","0:2524","0:2597","0:2650"],"why":"the five gates in the ramparts, so that the way through each shows; the island trim keeps the walk on top"},
     c([290.7,269.5,292.8,277.5],22,"the canyon rim over the west end of the tunnel, floor 10 to 20")]
T={"format":"remapster-trim/2","trims":[
 {"name":"island","why":"the canyons and tunnels of Zaralda Island and the outer islands, with the upper floor on top","target":[{"source":"main"},{"source":"sub"}],"ops":ops()},
 {"name":"lower","why":"the tunnels that run under the canyon floors and the ways through the rampart gates, which the island trim hides","target":[{"source":"main","level":0}],"ops":ops()+low}]}
json.dump(T,open('out/trim.json','w'),indent=1)
