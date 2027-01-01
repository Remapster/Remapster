import json
g=" Nothing behind the wall."
cov={
"S1":"The manor's room and name are gone; wall-17 closes the path at the shut door. Its two free ends meet the lawn edges. Clean.",
"S2":"The house is gone and wall-t75d5f runs on straight across its door. The raised ledge is as on the original. Clean.",
"S3":"All three houses are gone; the outer wall runs on unbroken from F-6 to G-7. Balcony ledges as on the original. Clean.",
"S4":"The tavern's room and name are gone; wall-45 closes the back of its balcony and meets both ends. Clean.",
"S5":"The Residential gate is closed by one straight wall; no floor, name or arrow behind it. Clean.",
"S6":"The house is gone and the street wall runs on across its door. Balcony as on the original. Clean.",
"S7":"Tanners' Guild and the sundries shop are gone with their names. The landing, its two flights and the gold strips stay, and the landing's wall is closed. Clean.",
"S8":"Grocery and the house at F-9 are gone; wall-t23f58 and wall-t6e882 run on closed. Clean.",
"S9":"wall-48 closes the Chateau gate from side to side."+g+" Clean.",
"S10":"Both shops are gone with their names; the wall behind the balconies is one closed line. Clean.",
"S11":"The house is gone; wall-5 closes its side and joins at both ends. Clean.",
"S12":"Both houses are gone; wall-tba93c runs on closed behind the balcony. Clean.",
"S13":"The West Ronfaure gate is closed between its piers."+g+" Clean.",
"S14":"The East Ronfaure gate is closed between its piers."+g+" The name Southern San d'Oria stands clear of walls and of Eastgate; its leader crosses only the street's edge and its dot is on open floor.",
"S15":"The stables keep their gold shape and outline and have no name. The data's new floor lies inside the shut house, out of reach, so it is rightly left out; the two small objects at H-11 are too small to draw.",
"whole":"Same ways, walls, lawns, stairs and landmarks as the original but for what is gone here; the texture shows no new road, building or barrier, and the data's floor past the four gates is rightly left out. Two names were carried over that do not hold here: door.dynamis (L-6) and door.dynamis-d (K-10), raised. No exit arrows on this map. Grid lines through street names, and South Auction House's leader, are as on the original. I did not go through the 187 listed drops; drawing.svg is the same file as in the last two reviews."}
new=[{"role":"decorator","cell":"K-10/a2","box":[1278,1238,1432,1402],"ids":["door.dynamis-d","door.dynamis"],
"severity":"medium","category":"wrong","title":"Two names of ways into Dynamis that this zone does not have",
"text":"door.dynamis-d (\"Dynamis - San d'Oria [D]\", dot at (1355, 1242) in Eastgate) and door.dynamis (\"Dynamis - San d'Oria\", dot at (1606, 716) by Lion Square) came over from the original, where they name the ways from Southern San d'Oria into Dynamis (N-02). This map is Dynamis - San d'Oria [D] itself: the first name points from the map to the map, and the second promises a way to zone 185. The table of exits in brief.md has one way out here, to Southern San d'Oria at (1458, 1271), and no way to either zone. A player would look for an exit at both dots. Right: take these two labels out with their leaders; teleport.southern-sandoria stays as it is. Also in: L-6, M-6, N-6 (door.dynamis), K-11 (the words of door.dynamis-d)."}]
json.dump({"format":"remapster-review-delta/1",
"summary":"Walls, floors and decor match the approved original but for what this zone lacks, and the gates and house doors are closed. Two names new on the original were carried over and are wrong here: they mark ways into Dynamis that do not exist inside Dynamis.",
"remarks":{},"coverage":cov,"new":new,"changes":[]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
i=r.index("An alternate of 230/0."); j=r.index("## Routes")
r=r[:i]+"""An alternate of 230/0. I looked at the 15 spots, the whole map beside its original, and the walk. One new finding (medium, decorator): the names "Dynamis - San d'Oria [D]" at K-10 and "Dynamis - San d'Oria" at L-6 came over from the original, but the ways they name are in Southern San d'Oria, not here. drawing.svg and decor.svg are the same files as in the last two reviews; labels.json is not.

"""+r[j:]
sub("dashed as F-07 asks and as on the original. Clear.","dashed as F-07 asks and as on the original. The second dot in Eastgate, \"Dynamis - San d'Oria [D]\" at (1355, 1242), names a way that is not here: raised.")
sub("the way ends at a plain wall. Clear.","the way ends at a plain wall. The dot \"Dynamis - San d'Oria\" at (1606, 716) reads as an exit, and there is none: raised.")
sub("In the last run the largest ones and those at M-5, L-7, G-8 and D-7 were cropped, not all 187. The drawing is unchanged, so I did not repeat it.","The first review cropped the largest ones and those at M-5, L-7, G-8 and D-7, not all 187. The drawing is unchanged, so I did not repeat it.")
sub("## Unsure\n","## Unsure\n\n- That no way leads from here to zone 185 or back into 294 rests on the brief's table of exits; the data has no such exit, and I know of no other source in this folder.")
open('out/report.md','w').write(r)
