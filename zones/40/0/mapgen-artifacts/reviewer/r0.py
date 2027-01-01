import json
new=[
{"role":"decorator","cell":"I-9/b1","box":[1146,1093,1304,1215],"ids":["dynamis-buburimu"],"severity":"medium","category":"wrong",
"title":"The map names a way into itself at I-9",
"text":"The label dynamis-buburimu, \"Dynamis - Buburimu\" with its leader and dot at (1150,1097), came over from the original, where it names the way from Buburimu Peninsula into Dynamis (N-02). This map is Dynamis - Buburimu itself: its link goes to zone 40, its own zone. A player reads it as a way on to another place, and the leader runs over the wall that closes I-9 onto the empty land behind. The game differs here: the brief's table of exits has no way into zone 40, only Buburimu Peninsula (118) at the marker (1142,1110). Right: the label and its leader are gone from labels.json, with nothing in their place; your handoff i9-closed-at-fence says too that no name belongs there. The wall and the road stay as they are."},
{"role":"decorator","cell":"F-7/b3","box":[572,769,753,923],"ids":["teleport.maw_abyssea_right:215"],"severity":"medium","category":"wrong",
"title":"The map names a maw to Abyssea that its data does not have",
"text":"The label teleport.maw_abyssea_right:215, \"Abyssea - Attohwa\" with its leader and dot at (749,919), came over from the original, where it names the Cavernous Maw of Buburimu Peninsula (N-02). This zone's data has no such teleport: the brief's tables of exits and markers, exits.json and features.geojson list none, only the dynamis_threshold at I-9, and the game map, the texture and the 3D view show nothing at the spot but ground and rock. So the name promises a way out that is not here (T-04: an event is drawn as it is in the event). Right: the label and its leader are gone from labels.json, with nothing in their place."}]
cov={
"S1":"The F-6 tunnel is gone; wall-2 runs on across its mouth and meets wall-tb8434 without a gap. The loose rock wall-62 stands free in front, as the remark asks. Nothing behind.",
"S2":"The K-6 cave is gone; wall-t040ba.1 runs round the small corner of beach to the coast line and joins it, as the remark asks. Nothing behind.",
"S3":"The D-7 way ends at the new rocks, about (559,853), where wall-tccfd0 and wall-td1b43 meet. Nothing behind. The name Abyssea - Attohwa at the picture's edge is raised at F-7.",
"S4":"The F-10 cave, its name and arrow are gone; wall-tb4765 runs down to the shore and joins wall-te314c. The pale wall-t47443 is as in the original.",
"S5":"wall-tb7e8e closes I-9 along the fence and meets wall-te83aa; 3D shows the fence from rock to rock. But the label dynamis-buburimu, new from the original, has its dot here and its leader over that wall: raised.",
"whole":"Coast, islets, roads, hills, landmarks and ground are as on the original, and the five closed ways have no exit name or arrow. Two names new from the original do not hold in this zone: Dynamis - Buburimu (I-9) and Abyssea - Attohwa (F-7), both raised. The other five names are right. The covered way at G-10 is as in the original."}
json.dump({"format":"remapster-review-delta/1","summary":"The drawing is right: all five ways that are gone here are closed, and the rest follows the original. Two names that came over from the original are wrong in this zone: Dynamis - Buburimu names a way into the map itself, and Abyssea - Attohwa a maw that this zone's data does not have.","remarks":{},"coverage":cov,"new":new,"changes":[]},open("out/review-delta.json","w"),indent=1)
p="out/report.md";s=open(p).read()
i=s.index("## Routes")
s="""# Review r0 of 40/0, Dynamis - Buburimu (sixth loop, regeneration ticket #2087)

Two new findings, both medium and for the decorator. Two names came over from the original, Buburimu Peninsula, and are wrong here:

- **"Dynamis - Buburimu" at I-9** names a way into the map it stands on.
- **"Abyssea - Attohwa" at F-7** names a maw that this zone's data does not have.

The drawing itself has no new fault. The closings at D-7, F-6, F-10, I-9 and K-6 stand.

"""+s[i:]
s=s.replace("as in the texture. Clear.","as in the texture. The name Dynamis - Buburimu with its leader over that wall is raised.")
s=s.replace("- Outpost, E-7, to","- Outpost, E-7, by the road to F-7: the name Abyssea - Attohwa points at bare ground by the cliff; raised.\n- Outpost, E-7, to")
s=s.replace("## What I am unsure of\n","""## What I am unsure of

- **The maw at F-7.** No data of this zone lists it, and 3D shows none, but a maw may be a character of the game and not part of the ground, so the 3D view alone proves nothing. I know of nobody who looked in the game.
- **A name for the way out at I-9.** The brief lists Buburimu Peninsula (118) at the marker (1142,1110), set by hand. The remark gone-exit-i9 closes the way, and the handoffs want no name there, so I ask for none. Whether the maps of Dynamis should name their way out is for the editors.""",1)
a=s.index("- drops: ");s=s[:a]+"""- drops: 17 beside walked floor are not in the original's list, the tallest 1.3 yalm and all short. I read the list this time and cropped none of them.
- labels and leaders pass the two wrong names: they check only where a name stands.
- gone.md: nothing is gone.
"""
s=s.replace("I saw nothing across it in 3D.","an earlier review saw nothing across it in 3D.").replace("and I saw nothing across it in 3D","and an earlier review saw nothing across it in 3D")
open(p,"w").write(s)
