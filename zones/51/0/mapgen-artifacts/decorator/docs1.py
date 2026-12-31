import json
H=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('tower-octagons','z1f2-leader','aydeewa-numbers')]
T={'aydeewa-signs':"Wajaom Woodlands has ten tunnels to Aydeewa Subterrane, so the finished map has a sign at each (E-12) in place of the six names. The decorator's preview still shows the names. In the preview, bushes and the mountains of Zfech Rise lie under the names of z1fa and z1f4 and under the leaders of z1f0, z1f8 and z1fa; that is meant, as none of those names and leaders is on the finished map. svgq.py labels and leaders report them for the same reason. The bushes keep about 26 px clear of the far end of each tunnel, for the signs.",
'bushes':"96 clumps of bushes stand for the clusters of the game map, for woods-not-hills. Only what is on the finished map holds them back, so no longer a name of Aydeewa Subterrane (F019). Each is moved at most 44 px, to stay off floors, walls, tunnels, names and towers. Where the land is narrow the clump is smaller than on the game map. 6 clusters without room are left out, at about (880, 1028), (1340, 805), (1480, 885), (1015, 1700), (965, 1165) and (1435, 1235).",
'zfech-place':"The mountains of Zfech Rise stand at x 732 to 1087, y 892 to 1004, over the place of the game map's figure (F019). They leave a gap at x 844 to 886 for the sign of z1fa and its number. The name stands under the two eastern mountains, about 35 px below its printed place, clear of the grid line y 960."}
for e in H:
    if e['id'] in T: e['text']=T[e['id']]
    if e['id']=='zfech-place': e['applies_to']['box']=[730,840,1140,1050]
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F019","reply":"fixed","text":"The three clusters have their clumps, at about (909, 863), (1012, 857) and (1108, 894); the last is smaller and stands 28 px further east, beside the mountains. The mountains of Zfech Rise moved back to x 732 to 1087, one west and two east of the sign of z1fa and clear of its number. The name stands under the two eastern ones. The bushes were placed again without the names of Aydeewa Subterrane: 96 of 102 clusters have a clump now, 92 before, and some near those names grew. The six left out have no room between walls, towers, mountains or other clumps. The label z1fa is unchanged.","changed":["zfech-rise","relief.zfech-rise","northern-way","central-woods","eastern-woods","judenah"]}],open('out/replies.json','w'),indent=2,ensure_ascii=False)
s=open('out/report.md').read()
s=s.replace("decorator, round r0\n","""decorator, round r1

## Round r1
- **F019**: fixed. The land north of Zfech Rise has its three clumps of bushes. The mountains stand over the game map's place again, with a gap for the sign of z1fa, and the name stands under them.
- All bushes were placed again without the names of Aydeewa Subterrane in the way, since the finished map has signs there. 96 of 102 clusters now have a clump.
- The cartographer took out the plans of the watchtowers. The three towers stand on plain floor and needed no change.
- In the decorator's preview the names of Aydeewa Subterrane now lie over bushes and mountains. The finished map does not have those names.

What follows is the report of r0, brought up to date.
""",1)
s=s.replace("92 clumps of two or three bushes stand at the clusters of the game map, 10 clusters had no room.","96 clumps of two or three bushes stand at the clusters of the game map, 6 clusters had no room.")
a=s.index("- **leader-beside-wall**"); b=s.index("\n",a); s=s[:a]+"- **leader-beside-wall** (F017): settled. The finished map has a sign there, and neither the name nor the leader."+s[b:]
a=s.index("- **The preview shows no signs**"); b=s.index("\n",a)+1; s=s[:a]+"- I know the place of only one sign, that of z1fa, from F019. The bushes keep about 26 px clear of the ends of the other tunnels.\n"+s[b:]
s=s.replace("- **Map numbers** (#92): six names of Aydeewa Subterrane moved, so that each number stands clear and close to its name.","- **Map numbers** (#92): only names of Aydeewa Subterrane have a number, and signs take their place.")
open('out/report.md','w').write(s)
