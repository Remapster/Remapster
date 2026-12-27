import json
C=["cartographer","reviewer"]; D=["cartographer","decorator","reviewer"]
def e(id,f,t,b): return {"id":id,"for":f,"text":t,"applies_to":{"box":b}}
h=[
e("closed-ranguemont",D,"Row 2, 4, 7: rocks close the way. The walkable floor ends at px x 694 (y 1352 to 1366): close the wall there. The pictures still show the tunnel behind, px x 652 to 694; leave it out (E-11).",[162,336,174,343]),
e("closed-batallia",D,"Row 1, 6, 12: rocks and a fallen trunk close the way. The trunk is an arch and looks open in 3D, but the walkable floor ends at px y 1421 (x 1063 to 1078): close the wall there. The pictures still show the tunnel behind, px y 1421 to 1459; leave it out (E-11).",[264,355,271,366]),
e("closed-xarcabard",D,"Row 5, 9: a rockfall closes the way. The walkable floor ends at px x 819 (y 807 to 822): close the wall there. The pictures still show the way west of it, px x 703 to 819, and a strip of high ground south of it; leave both out (E-11).",[175,191,205,212]),
e("closed-feiyin",D,"Row 3, 16: a fallen grating closes the mouth of the gate building. The walkable floor ends at px y 583: the straight wall at the front of the building closes it. Leave out the hall behind, px (1238, 512) to (1259, 583) (E-11). With the hall gone, F001 (its sides dashed or solid) has nothing left to apply to.",[309,127,315,146]),
e("behind-feiyin-gate",C,"The strip of snow round the back of the gate building, px (1170, 499) to (1324, 585), has no way in here. By the earlier handoff (feiyin-behind) it had none in the original either. So it is not land people can no longer reach, and F-03 (paler lines) fits better than E-11. It does lie behind the closed gate, though: the reviewer decides.",[292,124,331,147]),
e("tower-grilles",D,"Rows 7, 8, 10, 11, 13, 14 and 15 name exits; six of them are the tower stairs. In each tower an iron grille stands across the stairs. People can walk the upper flight as far as the grille, so that piece stays (E-11) and ends with a wall at the grille: northwest px (752, 897), north (1104, 897), middle (1008, 1057), southwest (865, 1200), south (1072, 1311), east (1217, 1040). The tower-stairs picture shows the stairs about 16 px further; leave that part out, floor, sides and steps.",[186,219,312,332]),
e("cut-towers",["reviewer"],"The game map draws the six towers. The glacier trim cuts their roofs, and the front of the gate of Fei'Yin, because walkable floor lies under them. They stay landmarks in the drawing.",[184,132,331,332]),
e("trim-unchanged",C,"trim.json is the same as in the last run, so pictures and traced lines have not moved. What lies behind the closings is still in the pictures: a trim removes only what hides floor.",[162,124,347,366])]
# exits that are tower stairs: rows 8, 10, 11, 13, 14, 15
for x in h:
    x["text"]=x["text"].replace("Rows 7, 8, 10, 11, 13, 14 and 15 name exits; six of them are the tower stairs.","Row 8, 10, 11, 13, 14, 15: the tower stairs.")
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
