import re,json
p='out/drawing.svg'; s=open(p).read()
def d(i,old,new):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]+)'%i,s); assert m and m[2].count(old)==1,(i,old)
    s=s[:m.start(2)]+m[2].replace(old,new)+s[m.end(2):]
d('floor-1','L694,1351 L698,1355 L694,1360','L698,1352 L697,1358 L694,1361 L694,1365')
d('wall-t3b565','L694,1351','L698,1352')
d('wall-20','M694,1351 L698,1355 L694,1360 L698,1364','M698,1352 L697,1358 L694,1361 L694,1365 L698,1364')
d('floor-1','L1068,1416 L1072,1421 L1078,1424','L1068,1417 L1070,1420 L1077,1421')
d('wall-23','L1068,1416 L1072,1421 L1078,1424','L1068,1417 L1070,1420 L1077,1421')
d('wall-t33d4b','M1078,1424','M1077,1421')
open(p,'w').write(s)
both=["decorator","reviewer"]
def e(i,b,t,**k): return {"id":i,"for":both,"text":t,"applies_to":{"box":b},**k}
H=[e("no-exits",[694,586,1386,1424],"Rows 7 to 16: all ten exits of the original are gone here, so the whole map is one closed area with no way out. That is right for this map.",meant=True),
e("ranguemont-blocked",[650,1350,699,1367],"Rows 2, 4 and 7: rocks close the way. The map ends at the wall at x 694 to 698. Floor and lines of the tunnel behind (x 652 to 694) are left out (E-11). No exit label, nothing drawn behind."),
e("batallia-blocked",[1062,1415,1079,1460],"Rows 1, 6 and 12: rocks and a fallen trunk close the way. The map ends at the wall at y 1417 to 1421. The tunnel behind (to y 1459) is left out (E-11). No exit label, nothing drawn behind."),
e("xarcabard-blocked",[703,777,823,820],"Rows 5 and 9: a rockfall closes the way. The map ends at the wall at x 819 to 822. The way west of it is left out (E-11). No exit label, nothing drawn behind."),
e("feiyin-blocked",[1239,531,1258,587],"Rows 3 and 16: a fallen grating closes the gate. The wall runs straight through at y 586. The hall behind it, floor and both sides, is left out (E-11), so F001 has nothing left to apply to. No exit label."),
e("feiyin-behind",[1168,498,1324,587],"The snow round the back of the gate building stays, with pale lines (F-03): the original draws it the same way, as land nobody reaches there either, so it is not land people can no longer reach (E-11). Its floor now also runs where the hall was, under the gate building. If the reviewer or an editor wants it left out, floor-9 and wall-5 go and the wall at y 586 stays.",meant=True)]
for n,b,g in [("northwest",[748,880,756,904],"y 897"),("north",[1100,880,1108,904],"y 897"),("middle",[1004,1040,1012,1064],"y 1057"),("southwest",[848,1196,872,1204],"x 865"),("east",[1200,1036,1224,1044],"x 1217"),("south",[1068,1304,1076,1328],"y 1311")]:
    H.append(e("grille-"+n,b,"An iron grille shuts the stairs down to Pso'Xja at %s. People can walk as far as the grille, so that piece of the covered way stays, with a line of its own class across its end; it is 2 px shorter than in the original. Any steps past %s go. No exit label."%(g,g)))
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The hall is gone: style guide E-11 and the ticket (#350) leave out what lies behind a closing on an alternate. wall-28, wall-29 and the hall's floor are removed, so there are no sides left to dash. The closing wall-27 stays.","changed":["wall-28","wall-29","floor-7","floor-8","floor-9"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Dynamis - Beaucedine, 134/0, round r0

Done for the ticket (#350): nothing is drawn behind a closed way any more (E-11). All other lines are as they were.

| rows | place | what was done |
|---|---|---|
| 2, 4, 7 | way to Ranguemont Pass | Floor and lines behind the rocks taken out. The wall closes the way at x 694 to 698, along the end of the walkable floor. |
| 1, 6, 12 | way to Batallia Downs | Floor and lines behind the trunk taken out. The wall closes the way at y 1417 to 1421, along the end of the walkable floor. |
| 5, 9 | way to Xarcabard | Floor and lines behind the rockfall taken out. The wall at x 819 to 822 stays. |
| 3, 16 | gate of Fei'Yin | The hall behind the fallen grating taken out. The wall at y 586 stays. |
| 8, 10, 11, 13, 14, 15 | six towers | The covered way now ends at the grille, 2 px earlier than before, with its line across the end. |

## Findings

- F001: fixed. The hall is gone, and with it the two sides that were to be dashed.

## Unsure

- The snow round the back of the Fei'Yin gate building stays, with pale lines. The original draws it that way too, as land nobody reaches, so F-03 fits better than E-11. It does lie behind the closed gate: the reviewer decides.
- With the hall gone, that snow runs on under the gate building, where the hall was.

## Checks

- lint names only the 14 loose ends the approved original has too. reach names only the snow behind the gate.
- drops still lists places with no drawn line. They were left alone, as only the closings were to change.
- The type and line breaks of the label "Sea of Shumeyo" are the decorator's.
""")
