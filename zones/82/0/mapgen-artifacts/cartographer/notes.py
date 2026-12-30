import json
p='out/handoff.json'; h=json.load(open(p)); by={e['id']:e for e in h}
by['palisades-free']['text']="Palisades that bar only part of a way: wall-63 and wall-64 (I-9), wall-65 (I-7). wall-61 (J-8), wall-62 (I-6) and wall-66 (G-6) now close their valleys from side to side: see palisades-closed."
def add(i,who,box,t,**k): h.append({"id":i,"for":who,"applies_to":{"box":box},"text":t,**k})
D=["decorator","reviewer"]
add('palisades-closed',D,[900,715,1275,1020],"By the editor's remark palisades-to-the-rock, wall-61, wall-62 and wall-66 run without a gap to the rock or the lake shore. The check of ways therefore calls z2a2 (Batallia Downs [S]) and z2a4 (northern Vunkerl Inlet [S]) not reachable. That is meant: people get over wall-61 on its platform. The land behind stays, as it has exits and people reach it.",meant=True)
add('oneway-j8',D,[1254,968,1274,984],"One-way drop (E-09): the platform at wall-61 has its ramp on the west side. People go over at 1264,976 from west to east only. It needs the red arrow, pointing east.")
add('oneway-g6',["decorator","reviewer","editor"],[906,820,926,840],"Probably a one-way drop too: the platform at wall-66 is built like the one at wall-61, with its ramp on the south-west side, so people would get over at about 916,831 from south-west to north-east. Seen in 3D and in stops.geojson (it stops people from the north-east only); the remark palisades-to-the-rock names only wall-61. Decorator: red arrow as at J-8. Editor: please confirm.")
add('oneway-j11',D,[1228,1406,1268,1436],"One-way drop (E-09) at ledge-300, by the remark southeast-bank-ledge: people coming from the gate at J-12 get down over the platform at 1250,1421, from south to north; nobody can walk up. It needs the red arrow, pointing north.")
add('river-closed',D,[1160,1008,1272,1452],"By the remark river-gaps-closed the river has no crossing at (1168,1115), (1178,1199), (1242,1359) and (1265,1388). wall-11 now holds the banks of the old wall-11, wall-13 and wall-10; wall-9 those of wall-9, wall-8 and wall-7. The water must run through, and any log, bridge or stones at these four places go. The other crossings stay open.")
add('original-lines-left-out',["reviewer"],[1330,785,1550,1225],"wall-300, wall-301 and wall-302 came in with the original's change and are removed: they stood in the land behind the palisades wall-58 and wall-59, which this map leaves out (E-11). The rest of wall-301 lay on wall-36 and wall-37, and shut the exit z2a4 at 1544,775.")
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Jugner Forest [S], round r0

The run is for the changes on master: three new remarks, and what came in from the original (104/0). No open findings.

## Remarks
- **palisades-to-the-rock**: done. `wall-61` (J-8), `wall-66` (G-6) and `wall-62` (I-6) run on through the given points to the rock, and `wall-62` to the lake's shore. The south end of `wall-61` now ends on the rock line too; it was 3 px short.
- **southeast-bank-ledge**: the line had already come in from the original as `ledge-300`, with exactly the given points and the class of `ledge-1`. It meets the rock and the river's west shore, so I left it as it is.
- **river-gaps-closed**: done at all four places, banks and floor hole. `wall-11` now holds the old `wall-11`, `wall-13` and `wall-10`; `wall-9` holds the old `wall-9`, `wall-8` and `wall-7`. All other crossings stay open.

## From the original
- Kept: the new ledges (`ledge-301` to `ledge-325`). On an overview of the whole map, the height map and the barriers show the same drops here.
- Removed: `wall-300`, `wall-301` and `wall-302`. They stood in the land behind the palisades at K-7 and J-9, which this map leaves out (E-11). The rest of `wall-301` doubled `wall-36` and `wall-37`, and shut the exit to Vunkerl Inlet [S] at L-6.
- The brief's list "Not carried over": nothing brought over. `floor-1` at K-7 and `floor-2` lie in land that is left out, `floor-10` belonged to a cave exit that is gone here, and `wall-36` already has the line at K-6.

## Checks
- The check of ways calls Batallia Downs [S] and the northern Vunkerl Inlet [S] unreachable, as the remark expects. The other four exits are reachable.
- The check of drops still lists drops beside walked floor with no line. I did not go through them: this round draws only what the remarks and the original's change ask for.

## Unsure
- `wall-66` at G-6 has a platform like the one at `wall-61`, with its ramp on the south-west side. So people probably get over it, from south-west to north-east only. The remark does not say so; the handoff asks the editor.
- Spore Hollow: the game map prints the name between the valley at L-6, which is open, and the land at K-7, which is left out. The data does not say which of the two it names.
""")
