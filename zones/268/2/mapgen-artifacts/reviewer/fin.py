import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave reads at once: all ways are open, all walls close, and the basin is water as on the game map. The one teleport people leave by now has its zone's name, Ceizak Battlegrounds, small and pale. Left are the height tone, which shows only the low dead end, and a question to the editors about the direction of the two teleports."
d['remarks']={"decorator:ticket-2026-12-31":"Followed in its aim, not to the letter. The brief marks (1040, 907), Ra'Kaznar Inner Court, as a place where people only arrive, and N-02 gives those no name. The teleport that leads out is the low dead end at (973, 965), and the picture of N-02 shows that dead end with Ceizak Battlegrounds. That name is there, type door, clear of the walls. The direction is asked of the editors in a new data finding. The tone part is F001: still open, as only the low dead end differs."}
d['new']=[{"role":"data","cell":"H-7/c3","box":[944,884,1064,1000],"ids":["teleport.ceizak"],"severity":"low","category":"correctness",
"title":"Which of the two teleports leads out?",
"text":"decorator:ticket-2026-12-31 asks for the name Ra'Kaznar Inner Court at (1040, 907). The brief says people only arrive there, and only leave at (973, 965), to Ceizak Battlegrounds. The map follows the brief: Ceizak Battlegrounds is named, Ra'Kaznar Inner Court is not. The picture of N-02 agrees with it, but the text of N-02 says H-7, which is the cell of the Ra'Kaznar marker; the other one is in H-8. Both markers were set by hand, and nothing in this folder settles the direction. Please confirm it in the game. If people can leave at (1040, 907), Ra'Kaznar Inner Court is missing there, type door. If not, the map is right as it is. Also in: H-8."}]
d['changes']=[{"id":"F001","status":"open","why":"Partly better: the low dead end (-10) is now a shade darker, #e3c27e against #eac883, and changes at about (1025, 978) on the ramp. The hall (0), the upper caves (10) and the high dead end (20) still have one colour, #eac883, so the ramps at G-8 and I-9 and the climb in H-7 do not show. mg tone says no point is set and one step is 15 yalms, more than the 10 between these floors. The cartographer did not run, so nobody has tried closer points yet. Still low: the ways read without it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 268/2

All 27 cells looked at. Lint, doors, labels, leaders and decor-check report nothing; reach lists only the closed cave, which is meant. Nothing sends the map back: F001 stays open (low), and one new low finding asks the editors a question.

## The ticket

- **Name.** The ticket asks for Ra'Kaznar Inner Court at (1040, 907). The decorator set Ceizak Battlegrounds at the other dead end, (973, 965), instead. I agree: by the brief people only arrive at the first and only leave at the second, N-02 names no place of arrival, and its picture shows this dead end with Ceizak Battlegrounds.
- **Tone (F001).** The low dead end is a shade darker now. The hall, the upper caves and the high dead end still have one colour.

## Routes

- Low dead end (H-8) to the large hall (H-9): clear; the name stands just above the tip of the dead end.
- Large hall to the south-west cave (F-9) by G-9, G-8, F-8: clear; the ramp at G-8 does not show as one (F001).
- Fork at G-8 to the high dead end (H-7) by F-8, F-7, G-6, H-6: clear, both ways round the rock in F-7 are open. The dead end has no name, and the map does not say why it ends: raised as the question of direction.
- High dead end to the north-east cave (I-6), then I-7, J-7, J-8 to the east cave: clear; the side caves in I-7 and J-7 and the short dead end at I-7/I-8 are closed, as on the game map.
- East cave to the large hall by I-9: clear; the ramp does not show as one (F001).
- Large hall to the basin (H-10): the shore line closes the way, and the data has an unseen wall along it.

## Unsure of

- **Direction of the teleports.** Both markers were set by hand, and the text of N-02 says H-7, where the Ra'Kaznar marker is. Only somebody in the game can settle it.
- **Tone.** I did not try other points with mg tone, so I do not know whether its minimum range allows closer ones.
- **Crystals.** The decorator saw a small violet crystal in each dead end. The game map draws neither, so leaving them out is no finding.
- **South basin.** The data has a dark bed and no water surface. The map follows the game map, which tints it as water.
- **Drops.** 89 short drops have no line, the tallest 2 yalms. By the pictures and the cartographer's handoff they are stalagmites and the foot of rock walls; I did not look at each in 3D.
""")
