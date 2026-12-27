import json
json.dump([{"id":"F003","reply":"refused","changed":["stairs-spiral"],"text":
"The ramp of 158/5 has real steps, so F-08 asks for the lines. To see them: ./mg view 158 5 --at 1052,1052 --yaw 235 --height 47.6 --pitch -8 --fov 60 --filter detail. The risers stand out one behind the other and end in a sawtooth at the outer wall. From above or steeply down they vanish, as treads and risers share one texture. The heights agree: 42 px from the centre, the floor of turn-5 is level at 48.24 yalm from 94 to 98 degrees, 48.54 at 100 to 102, 48.74 at 104 to 108, 49.04 at 110 to 112. That is a riser of 0.2 to 0.3 yalm about every 6 degrees, some 60 a turn. Measured every 10 degrees or as an average they look like an even slope, and each riser is under the 1 yalm that the steps picture marks. The texture has lines across the climb too. The game map draws no steps, but F-08 goes by texture and heights. On 158/6 you are right that the maps should agree, but I could not settle from here whether its ramp has steps: look at it from as low; if it has, it lacks the lines. What I changed: the lines now fit the new round walls."}],
 open("out/replies.json","w"),indent=1)
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="spiral-is-stairs":
        e["for"]=["reviewer","cartographer"]
        e["text"]="The spiral has real steps, against the cartographer's correction in one-ring and F003: level treads of about 6 degrees with risers of 0.2 to 0.3 yalm, some 60 a turn, seen in ./mg view 158 5 --at 1052,1052 --yaw 235 --height 47.6 --pitch -8 --fov 60 --filter detail. An even average climb does not rule them out. 40 lines are drawn, about 5.5 px apart in the middle of the ramp. In the east two lines end free at the mouth of the foot passage: they are steps of the turns above, the foot itself is flat there. Whether the ramp of 158/6 has steps too is not checked."
json.dump(h,open(p,"w"),indent=1)
p="out/report.md"; t=open(p).read()
t=t.replace("round r0\n\nNo remarks and no findings were open.","round r1\n\n## Findings\n- **F003, refused**: the ramp has real steps. A low view up the flight shows the risers, and the floor heights stay level on each tread and jump 0.2 to 0.3 yalm about every 6 degrees. The stair lines stay, and are fitted to the new round walls.\n\nThe new floorplan touches nothing else of the decor. The tower outline is unchanged.")
t=t.replace("- Three stair lines end free","- Whether the ramp of 158/6 has steps as well. The views from here did not show it clearly. If it has, that map lacks its stair lines.\n- Two stair lines end free")
open(p,"w").write(t)
