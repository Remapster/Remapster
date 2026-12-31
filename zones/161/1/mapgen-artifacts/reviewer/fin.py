import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The middle way at the west gate now ends at a wall, as west-gate-middle-shut asks, and the two low side ways beside it stay open to 161/2. The rest is right: halls, ledges, stairs, rooms, east gate and the exit to Xarcabard. No finding."
d['remarks']={"cartographer:west-gate-middle-shut":"followed: wall-6 closes the way at x 728 from y 985 to 999 and joins wall-t26cf2 and wall-1, whose ends lie at x 728; floor-11 is gone; the side ways at y 967 to 979 and y 1005 to 1017 are open and fade out westwards"}
json.dump(d,open(p,'w'),indent=1)
