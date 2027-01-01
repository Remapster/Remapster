import json
p='out/labels.json'; d=json.load(open(p))
l=[x for x in d['labels'] if x['id']=='teleport.hall_of_transference'][0]
l['anchor']['map']=[1277,928]; l['label']['offset']=[-37,94]
l['note']=("brief: table of exits, Hall of Transference (14) at (1277, 922); the dot is on the device there. By N-02 and ticket-2026-12-31 the name of the zone this teleport leads to, as a door. "
 "The game map prints no name. Two lines and a leader: beside the device on the floor it crosses the island's west wall and reads as the island's name")
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"hall-of-transference-name","for":["reviewer"],"applies_to":{"box":[1170,915,1315,1055]},
"text":"This answers F004: by N-02 and remark ticket-2026-12-31 the teleport at J-7 has the name Hall of Transference, small and pale (type door), with a leader to the device. Signs that people leave here and do not only arrive: the brief's table of exits says it leads to zone 14, its marker carries that zone, and the data has an event box on the device (e0g0), 3.5 yalms wide like those of the memory streams. The other four promyvion_exit places have boxes of 2.8 yalms and no zone, so they have no name. The data does not say what the event does."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; r=open(p).read()
new='''# Decorator, map 16/0, r0

## This run, round r0

One new remark, no findings for the decorator.

- ticket-2026-12-31: it holds, and is done. The round device in J-7 now has the name Hall of Transference, small and pale (type door), on two lines south of the island, with a thin line to a dot on the device.
- Why it counts as a way out and not only a place of arrival: the brief's table of exits says it leads to zone 14, its marker carries that zone, and the data has an event box on the device (e0g0), as wide as those of the memory streams (3.5 yalms). A plain arrival in this data, z0g1, is a zone line marked as arrival.
- The other four devices (886,863; 949,1059; 1342,1567; 1410,674) have smaller event boxes (2.8 yalms) and no zone. They get no name.
- Why it has a line: on the floor beside the device the name crosses the island's west wall, and looks like the name of the whole island.
- This answers F004 with a name. The handoff tells the reviewer.
- Unchanged: decor.svg, and the name Spire of Holla. The remarks spire-tower-from-front, spire-no-exit-arrow and grid-signs-at-edges stay as done in the last run.
- Looked at: the whole preview, J-7 close up beside the texture map, and the device in 3D. The label, leader and decor checks are clean, but for the note that Spire of Holla is 177 px from its exit, which is meant.

## Earlier run, round r0 (ticket of the three Spire and grid remarks)
'''
old='# Decorator, map 16/0, r0\n\n## This run, round r0\n'
assert r.startswith(old); r=new+r[len(old):]
last='- The exit to Hall of Transferrence (F004) still has no name.'
i=r.rindex(last)
r=r[:i]+'''- Hall of Transference: the data shows that something happens on the device and where it leads, not the event itself. If a check in the game shows that people only arrive there, the name has to go (N-02).
- 20/0 is not in this folder, so its name was not compared. This one follows N-02. 20/0 may have no line to its device.
- The name is spelled Hall of Transference, as in the brief's table of exits. F004 and older reports write Transferrence.
'''+r[i+len(last):].lstrip('\n')
open(p,'w').write(r)
