import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"H-12":"Hall walls right, floor lies open. Same extra line in the landing at y 1516; diamonds in the walls data are ceiling and rightly left out.","H-13":"Hall ends at y 1644 as on the game map; the way past it is open and fades, the arrow starts at its end and Ro'Maeve stands below the tip. Clean."})
d['summary']="A clear, faithful map: the way runs open from Ro'Maeve to the shrine, and walls, gates, water and stairs sit on the data and match the game map. Two blemishes remain, both from compose: the gate arms end square, and the landings in the south hall have one stair line too many."
d['new']=[
{"role":"compose","cell":"H-6/a1","box":[980,706,1068,746],"ids":["wall-911","wall-921","wall-912","wall-922"],"severity":"low","category":"design","title":"The four gate arms end square, not tapered","text":"wall-911 and wall-921 end at y 712, wall-912 and wall-922 at y 1272, all in the open with no other line within 6 px. On the finished map each is cut off square at full width. By W-10 such an end tapers to a point over its last 28 px, and the game map lets these lines fade out. drawing.svg has them as plain lines, as the guide asks, so the taper is missing in compose. Also in: H-10."},
{"role":"compose","cell":"H-10/b2","box":[1012,1254,1036,1266],"ids":["stairs.hall-1","stairs.hall-2","stairs.hall-3","stairs.hall-4","stairs.hall-5","stairs.hall-6"],"severity":"low","category":"wrong","title":"An extra stair line in each landing of the south hall","text":"decor.svg leaves the landing between the two flights of a pair free, and the texture map shows it flat. The finished map has one more line in it, at y 1260, 1388 and 1516, so each pair reads as one long flight. The landing should stay plain floor. Also in: H-11, H-12."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 251/1 (Hall of the Gods)

The map is good to use: every cell was looked at, the way is open from end to end, and nothing is left for a role to fix. Two low findings go to compose: square ends on the four gate arms, and an extra stair line in each landing of the south hall.

What I am unsure of:

- **Height tone.** The floor climbs from about 0 yalms at the exit to about 20 at the shrine, but its tone hardly changes. One step of tone is 15 yalms here (`mg tone`), as the map's range is under the minimum. I raised no finding, as H-01 says a map with little height hardly changes colour. An editor may want it stronger.
- **Tops of the two gates.** They are drawn at full strength as upper floor. The surveyor and the cartographer saw no way up; I did not check this in 3D. If nobody can reach them, F-03 may ask for paler lines, but F-06 keeps a bridge nobody reaches, and the game map draws these edges as strongly as the rest.
- **Checks.** `finish` lists loose ends and drops. The loose ends are the gate arms (finding), the sides of the platform's steps and the statue bases, which the landmarks close. I read the tallest drops as ceiling and arm shapes of the gates trim beside or over the way; I went through the first 12 lines of that list, not all of it.
""")
