import json
p='out/handoff.json'; h=json.load(open(p))
c=[e for e in h if e['id']=='chamber-clutter-left-out'][0]
c['text']="Sheds, crates, the rubble heap and the rock steps along the sides of the great chamber are left out, as on the game map. The upper rock steps are not low: see chamber-upper-steps. The same goes for the shelves in the four cells and the crates in the hall round (1059, 792) and (1050, 803)."
h+=[
{"id":"canal-bank-ledges-drawn","for":["decorator","reviewer"],"applies_to":{"box":[956,780,1030,888]},
"text":"Six short ledges (ledge-1 to ledge-6) stand where the tunnel mouths drop about 2 yalm to the canal banks, by the remark canal-bank-ledges. The ways over the bridge and onto the water work are open between them. No red arrow at any of the six: nobody has tried in the game whether people can drop there."},
{"id":"canal-banks-cut-off","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[960,512,1024,1153]},
"text":"The five pieces of canal bank have no open way to them on purpose: ledge-1 to ledge-6 close them off from the tunnel mouths, by the remark canal-bank-ledges. Their walls keep full strength, as it is not known whether people can drop onto the banks. If somebody finds that they cannot, F-03 asks for paler lines there."},
{"id":"chamber-upper-steps","for":["reviewer","editor"],"applies_to":{"box":[1047,1048,1194,1193]},
"text":"A question, nothing was changed: in the great chamber the upper rock steps stand 2 to 2.5 yalm above the ground before them (about -6.6 up to -4.3), in the west at x 1057, y 1125, in the east at x 1181, y 1112, in the south at x 1124, y 1183, with narrower ones between. The data gives no way up. W-05 would ask for a ledge there; the game map draws none, and the last runs left them out as low steps. The lower steps in front of them are about 0.5 to 1 yalm and need none. Should the upper ones get a line?"}]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("One remark, no open findings. The rest of the drawing is as the last run left it.","One new remark, canal-bank-ledges, and no open findings. Only the six ledges are new; the rest of the drawing is as the last run left it.")
r("## Remarks\n- small-loop-rocks-closed: done. ","""## Remarks
- canal-bank-ledges: done. Six natural wall lines stand at the drops, on the points the remark gives: four at the bridge, two at the water work. The height map agrees: about -0.5 at the tunnel mouths, about -2.5 on the banks. Each line ends on the bridge or water work line and on the canal's outer wall. The ways over the bridge and onto the water work are open, the banks and shore lines are unchanged, and the handoff asks for no red arrow.
- small-loop-rocks-closed: done in the last run and kept. """)
i=s.index("- The drops check lists 29"); j=s.index("- The wall lines file")
s=s[:i]+"""- Canal banks: they now have no open way to them, as the remark means it. Their walls keep full strength, because nobody has tried whether people can drop onto them.
- Great chamber: the upper rock steps along its sides are 2 to 2.5 yalm high, not low as the last runs wrote, and they have no line. W-05 would ask for one, the game map draws none. They were left as they are, and the handoff chamber-upper-steps asks the reviewer and the editor.
- The drops check still lists 29 places without a line. Those in the brick hall, the great chamber and the chamber at (1246, 1127) were looked at in the pictures: crates, sheds, a cart and rubble. The other ones, about 1.1 yalm high and at most 1.7 yalm long, were not looked at one by one.
"""+s[j:]
r("The change was made from the pictures L0 and L1 and the walkable floor.","The work was done from the pictures L0 and L1, the height map and the walkable floor.")
r("rubble, shelves and low rock steps","rubble, shelves and the rock steps in the great chamber")
open(p,'w').write(s)
