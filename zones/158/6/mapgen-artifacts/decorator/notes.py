import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ramp-plain':
        e['id']='ring-stairs'
        e['text']="The spiral way up is stairs, not a ramp as this handoff said before (F006). The ring has 36 step lines, one every 10 degrees, on the stairs layer. The data has 64 low rises in a full turn, 0.16 to 0.34 yalm each; one line for each would stand under 2 px apart at the shaft."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F006","reply":"fixed","text":"The steps are real, and my note that this was a plain ramp was wrong. 42 px from the centre, turn3 and turn5 rise 64 times in a full turn, by 0.16 to 0.34 yalm, at the same angles, and your first 3D view shows the risers. The ring now has 36 rm-s-stair lines on the layer stairs, one every 10 degrees, from the shaft's line (radius 19) to the outer wall (radius 51). They are 3.3 px apart at the shaft and 8.9 px at the wall, so the 4 to 6 px of F-08 hold only in the middle of the ring. The corridor's lines are unchanged. I cannot see 158/5 to compare.","changed":["stair-%d"%i for i in range(12,48)]}],open('out/replies.json','w'),indent=1)
open('out/report.md','a').write("""
## Round r3

- **F006, fixed**: the spiral way up is stairs. The ring has 36 step lines, one every 10 degrees, from the shaft to the outer wall. This replaces what rounds r0 to r2 said about a plain ramp.
- Unsure: the lines are 3.3 px apart at the shaft, closer than the 4 to 6 px of F-08. The finding asked for about 36, as on 158/5, which is not in this folder.
""")
