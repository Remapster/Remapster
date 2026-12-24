import json
h=[]
def a(id,who,text,box=None,**k):
    e={"id":id,"for":who,"text":text}
    if box: e["applies_to"]={"box":box}
    h.append(e)
D,R=["decorator"],["decorator","reviewer"]
a("gold-buildings",R,"The game map fills these with gold, so they have no outline and their doors stay shut in the street wall (R-06). Plain floor lies under them and shows past the street wall until the gold covers it. Corners of that floor: 452 (776,846 832,814 855,855 800,887); 448 (726,914 757,896 790,953 758,971); 451 (787,957 825,935 856,989 818,1011); 450 (828,1016 861,997 890,1047 857,1067); 445 (943,971 978,951 1012,1011 977,1031); 444 (1037,1069 1077,1046 1112,1108 1073,1132); 446 (852,1229 944,1176 974,1228 882,1281). 447 and the temple 449 stand free on the floor with nothing drawn round them. Let the gold reach these corners and the street wall.",[726,756,1116,1281])
a("gold-halls",R,"The game map has more gold with no floor under it, not drawn here: the hall between the street and the hall along the east alley's north side, the hall south of the east alley, the long hall at about (782,1055)-(922,1168), the small annex at about (751,960)-(792,1002), and the two towers off the bridge at about (868,700) and (1020,872).",[751,660,1210,1168])
a("tower-rings",R,"The great arcs round the plaza are the decorator's. Nothing of them is in the drawing.",[976,1200,1680,1920])
a("stables-under-street",R,"Room 443 lies 8 yalms under the street. It is drawn on walls-hidden, dashed, as wall-443 and not in interiors: compose draws a room there solid, because it dashes a room only under another room, and solid walls would seem to bar the street. The gap at (935,879) is its door. floor-3 on floor-L1 is the street over it.",[842,809,962,965])
a("yard-overhang",R,"The street juts out about 2 yalms over the yard on the north and west, so the yard's own wall lies a little outside ledge-t2fae3. It is left out: it would run some 5 px beside the ledge. The short wall in the yard is the low fence between earth and paving, which the game map draws too.",[882,873,990,972])
a("landings",R,"The three U-shaped landings are walls only, at half opacity: nobody reaches them, and the game map draws their outline with no bright floor.",[685,711,1045,1260])
a("pit-beside-street",["reviewer"],"The long narrow shape west of room 445 is a hole, 10 yalms deep. The game map has it as bare paper too.",[914,963,968,1042])
a("left-out-strips",["reviewer"],"Three narrow dead ends that can be walked are not shown open: the sunken strip along the west side of room 444, the slit between the infirmary and the temple terrace, and the strip east of the pier at (1140,1233). Each is about 2.5 yalms wide or less.",[944,1060,1156,1245])
a("stairs",D,"Plain floor where there are stairs: west court (790,890)-(825,935); yard, one long flight from (908,967) down to (948,943); down into the east alley (1012,1021)-(1042,1058); down into the south-west court (917,1112)-(938,1137), and from that court up to the strip in the north (885,1122)-(905,1142) and in the south (880,1180)-(905,1203); temple front (946,1135)-(980,1112) and its east corner (1003,1108)-(1016,1122); the wooden steps of the ways to Lower Jeuno, Ru'Lude Gardens and the Residential Area.",[790,890,1245,1420])
a("plaza-block",R,"The closed shape in the plaza is a hole in the floor where the game map draws a square block. It wants its landmark.",[1131,1293,1156,1315])
a("tone",["reviewer"],"Heights set by hand: main floor 0, lowest -30, highest 90, so that the yard at -8 comes out one step darker than the street.",[888,876,990,972])
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump({},open('scratch/x.json','w'))
