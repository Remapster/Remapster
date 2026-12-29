import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three caves, their tunnels, the seven passages and the two drops are all there, open where people walk, and follow the data. Open question for the editors: a rope hangs down each drop, so the two red one-way arrows may be wrong. One blemish: two of the ways past flare out instead of fading as a tunnel."
d['coverage']['G-8']="ledge-101 stands at the 10 yalm drop from wall to wall, shadow on the low west side, sign points west; a rope hangs down the face, so one-way is in doubt"
d['coverage']['G-9']="ledge-102 stands at the drop, sign points south to the low floor, but a rope hangs here too; the 8.8 yalm drop listed at (954, 1140) is a root with mushrooms, not floor"
d['new'].append({"role":"data","cell":"G-8/b3","box":[863,1005,975,1125],"ids":["drop.west-pocket","drop.south"],"severity":"medium","category":"wrong",
"title":"A rope hangs down both drops: are they one-way?",
"text":"Both drops have the red one-way arrow, on the ground that nobody can get back up. In 3D the same thing stands at the edge of each: a stump with a long rope or root that hangs down the rock face nearly to the lower floor, at about (892, 1024) and (957, 1088). See ./mg view 271/12 --at 880,1024 --yaw 90 --pitch 25 --gamma 1.8 and --at 957,1112 --yaw 0 --pitch 20. It looks like a place to climb, and the west pocket has no other way out. No handoff mentions it. The data here does not say whether players can use it, or in which direction. For the editors: can people climb up here? If so, drop.west-pocket and drop.south are wrong (E-09 is for drops that work one way only) and go; ledge-101 and ledge-102 stay either way. If people can only go down, all stays as it is. Also in: G-9, H-8, H-9."})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
s=s.replace("One finding, low: the ways past floor-102 and floor-103 flare out.","Two findings: one for the editors (medium), whether the two drops are one-way at all, and one low, the ways past floor-102 and floor-103 that flare out.")
s=s.replace("at ledge-101 and ledge-102. The island `reach` lists is meant.","at ledge-101 and ledge-102, so the lines are right. That there is no way back up is not certain: see below.")
s=s.replace("## Unsure\n","## Unsure\n\n- **Are the drops one-way?** A stump with a hanging rope or root stands at each edge, at about (892, 1024) and (957, 1088). It looks made for climbing, but nothing in the data says whether or which way it works. Somebody who can try it in the game should say. The red arrows depend on it.",1).replace("depend on it.\n\n-","depend on it.\n-")
open(p,'w').write(s)
