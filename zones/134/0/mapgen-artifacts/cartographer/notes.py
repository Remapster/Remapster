import json
A=['decorator','reviewer']
def e(i,t,b,meant=True,f=A):
    r={'id':i,'for':f,'text':t,'applies_to':{'box':b}}
    if meant: r['meant']=True
    return r
H=[
e('no-exits','Row 7 to 16: all ten exits of the original are gone here, so the whole map is one closed area with no way out. reach calls it an island; that is right for this map.',[694,586,1386,1424]),
e('ranguemont-blocked','Rows 2, 4 and 7: rocks close the way at x 694 to 698. The piece behind them can be seen but not reached, so its lines are pale. The tunnel ends at x 652, where the ground of the original is gone. No exit label.',[650,1350,699,1367]),
e('batallia-blocked','Rows 1, 6 and 12: rocks, a fallen trunk and crystals close the way at y 1416 to 1424. The piece behind them cannot be reached, so its lines are pale. The tunnel ends at y 1459, where the ground of the original is gone. No exit label.',[1062,1415,1079,1460]),
e('xarcabard-blocked','Rows 5 and 9: a rockfall closes the way at x 819 to 822. The way behind it is still in the data, but no path reaches it: same shape as in the original, with pale lines. No exit label.',[703,777,823,820]),
e('feiyin-blocked','Rows 3 and 16: a fallen gate lies across the mouth at y 581 to 585; the wall is drawn straight through at y 586. The hall behind it cannot be reached and has pale lines. Its sides are solid here and dashed in the original, because compose gives the lines it adds itself no pale tone. No exit label.',[1239,531,1258,587]),
e('feiyin-behind','The ground round the gate building was not reachable in the original either. Unchanged.',[1168,498,1324,587]),
]
for n,b in (('northwest',[748,894,756,904]),('north',[1100,894,1108,904]),('middle',[1004,1054,1012,1064]),('southwest',[862,1196,872,1204]),('east',[1214,1036,1224,1044]),('south',[1068,1304,1076,1314])):
    H.append(e('grille-'+n,'The way down to Pso\'Xja is shut by an iron grille on the stairs, about 2 px past the drawn end. The covered way keeps the length it has in the original and has a line of its own class across its end. No exit label. The stairs run down from the tower to the grille.',b,False))
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Dynamis - Beaucedine, 134/0, round r0

There were no remarks and no findings. Only the places in the brief's table were changed; all other lines are the original's.

| rows | place | what was done |
|---|---|---|
| 2, 4, 7 | way to Ranguemont Pass | Closed at the rocks (x 694 to 698). The short piece behind them stays, with pale lines, and ends at x 652 where the ground ends. |
| 1, 6, 12 | way to Batallia Downs | Closed at the rocks, trunk and crystals (y 1416 to 1424). The short piece behind them stays, with pale lines, and ends at y 1459 where the ground ends. |
| 5, 9 | way to Xarcabard | Closed at the rockfall (x 819 to 822). The way behind it keeps its shape, with pale lines. |
| 3, 16 | gate of Fei'Yin | Closed at the fallen gate. The hall behind it stays, with pale lines. |
| 8, 10, 11, 13, 14, 15 | six towers | An iron grille shuts the stairs. The covered way has a line across its end. |

## Unsure

- The grille was seen in the 3D view at the northwest tower only. At the other five the walkable floor breaks off, or the texture shows the same bar, at the same place.
- In the south the 3D view shows a gap under the trunk, with crystals in it. The walkable floor stops there, so the way is drawn closed.
- The hall of Fei'Yin has solid pale sides where the original has dashed ones. The walkable data goes on to y 512; the drawing keeps the original's end at y 532.
- The game map is that of the glacier and shows none of these closings.
- lint lists 14 loose ends. All are on lines of the original and were left alone.
''')
