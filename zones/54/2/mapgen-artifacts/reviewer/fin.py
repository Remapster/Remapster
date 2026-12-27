import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The two southern coast lines and the sea now fade out where the data ends, as the editor asked, and the measured coast is kept. The path, its loop and the inner caves are right and every way is open. Only the low finding on the piece past the exit to Talacca Cove is left."
d["remarks"]={"decorator:assumed-coast":"followed"}
d["new"]=[]
d["changes"]=[{"id":"F001","status":"open","why":"floor-3 is unchanged: it still runs round the bend to (880, 1408) and fades out to the east, while the arrow starts at about (846, 1435) and points south-west. The cartographer has not run since."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 54/2, after the remark assumed-coast

The remark is followed: coast.south-west ends at about (426, 1386) and coast.south at about (938, 1556). Both thin out to nothing, and the sea south of them fades into paper with no hard edge. F001 (low) stays open: the cartographer has not run since. Nothing new.

Unsure of:

- **Where the south-west coast begins to fade.** The remark says the shore is assumed below about y 1300. The line is still strong to about y 1340 and gone at about y 1386. I took this short piece as the fade the remark asks for.
- **Likeness to the other maps.** The remark names 54/1, 54/3, 54/10 and 54/11 as the model. Their finished maps are not in my folder, so I could not compare the fades.
- **Coasts in the north.** They follow the zone's other maps only loosely, as the decorator says. The remark does not name them, so I left them.
- **Drops with no line.** The check lists 173. I held the pictures against the height map, but did not go through the list one by one. What I saw there was timber, boulders or the feet of cliffs.
- **Wrecks, sea and west shore.** As before: the timber is simplified and not on the game map, the sea rests on the data and the game map's tint, and the west shore counts as out of reach.
""")
