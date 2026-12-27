import json
c=lambda i,w:{"id":i,"status":"fixed","why":w}
json.dump({"format":"remapster-review-delta/1","summary":"The nine maps fit together: the passages are open and in the same place on both sides, and the ruins, lantern pillars, round pillars and gate lanterns now have the same shapes on every map. One blemish is left: the ruin on 160/3 has a darker line than those on 160/1 and 160/2.",
"new":[{"map":"160/3","role":"decorator","cell":"F-9","box":[782,1130,826,1172],"ids":["stone-m1","stone-m2","stone-m3","stone-m4","stone-m4-top","stone-m5"],"severity":"low","category":"design","title":"The ruin of the low hall has a darker line than on 160/1 and 160/2",
"text":"The six shapes of the ruin have the dark brown line rm-s-building. The same ruins on 160/1 (G-6, I-9) and 160/2 (G-11 and others) have the paler line rm-s-decoration, so this one looks heavier (Z-01). Give the six shapes the classes rm-f-paper rm-s-decoration, as on those two maps. Their places and sizes are right."}],
"changes":[
c("F001","The ruin has its big block with the round pillar on it and its four smaller stones, at the places and nearly in the sizes of 160/2. Only its line is darker than there: that is a new low finding."),
c("F002","wall-3 is gone, and the floor runs on under the stones without a hole or shadow."),
c("F003","The lantern pillar is one circle of radius 7, as on 160/1 and 160/8."),
c("F004","The lantern pillar is one circle of radius 7 without the dot, as on 160/1 and 160/2."),
c("F005","All sixteen pillars have the dark line, as on 160/2, 160/5 and 160/8."),
c("F006","Both blocks carry their round pillar and the round stones are circles; seen beside 160/2, the ruins look alike."),
c("F007","Both lanterns are drawn, in the size and line of those on 160/2."),
c("F008","Both lanterns are drawn, in the size and line of those on 160/2.")]},open("out/review-delta.json","w"),indent=1)
s=open("out/report.md").read()
a=s.index("## Unsure")
s="""# Zone review r1, zone 160 (Den of Rancor)

160/1, 160/2, 160/3, 160/4 and 160/8 changed. They were looked at whole, and each finding beside the same thing on the other maps. All eight findings of r0 are fixed. The passages are as open as before.

One new finding, low: the ruin on 160/3 has a darker line than those on 160/1 and 160/2. My first finding named the shapes and places but not the line, and the decorator could not see 160/2.

The pillars round the chambers of 160/2 and 160/8 are drawn as wall lines, a little thinner and less round than the circles of 160/1 and 160/5. At normal size they look alike, so I raised nothing.

"""+s[a:]
open("out/report.md","w").write(s)
