import json
p="out/review-delta.json";d=json.load(open(p))
d["summary"]="The map reads well and follows its original. The two names that came over from the original and were wrong here, Dynamis - Buburimu and Abyssea - Attohwa, are gone with their leaders. No new finding."
d["changes"]=[{"id":"F004","status":"fixed","why":"The label dynamis-buburimu, its leader and its dot are gone from the map; the wall that closes I-9 is whole and the land behind it is empty."},
{"id":"F005","status":"fixed","why":"The label teleport.maw_abyssea_right:215, its leader and its dot are gone from the map; the cliff wall-t5ffe2 and the ground at F-7 are clean there."}]
json.dump(d,open(p,"w"),indent=1)
p="out/report.md";s=open(p).read()
i=s.index("## Routes")
s="""# Review r1 of 40/0, Dynamis - Buburimu (sixth loop, regeneration ticket #2087)

No new finding, and nothing is open. Two names had come over from the original, Buburimu Peninsula, and were wrong here. Both are gone with their leaders:

- **"Dynamis - Buburimu" at I-9** (F004), which named a way into the map it stands on.
- **"Abyssea - Attohwa" at F-7** (F005), which named a maw that this zone's data does not have.

Only these two labels changed since r0. The closings at D-7, F-6, F-10, I-9 and K-6 stand.

"""+s[i:]
s=s.replace("The name Dynamis - Buburimu with its leader over that wall is raised.","The name that stood there is gone (F004). Clear.")
s=s.replace("the name Abyssea - Attohwa points at bare ground by the cliff; raised.","the name that pointed at bare ground is gone (F005). Clear.")
s=s.replace("so I ask for none.","so I asked for none.").replace("I know of nobody who looked in the game.","I know of nobody who looked in the game. If there is one, its name comes back.")
s=s.replace("- labels and leaders pass the two wrong names: they check only where a name stands.\n","")
s=s.replace("I read the list this time and cropped none of them.","I read the list in r0 and cropped none of them.")
open(p,"w").write(s)
