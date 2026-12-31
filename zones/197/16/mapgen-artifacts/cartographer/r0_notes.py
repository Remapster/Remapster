import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='west-hole':
        e['text']="A hole high in the wall of the west chamber, which nobody reaches (F002). The game map draws it as an open stub, so it stays, with ledge-4 across its mouth and its own two walls paler (data-unreached). No red arrow here."
D=["decorator","reviewer"]
def a(i,box,t,f=D,**k): h.append({"id":i,"for":f,"text":t,"applies_to":{"box":box},**k})
a("step-g6",[918,798,940,810],"ledge-5, for the remark tunnel-step-ledges: a step of about 2 yalms across the tunnel. People get down from south to north only, tried in the game. E-09 asks for a red arrow, pointing north.")
a("step-g9",[854,1110,875,1120],"ledge-6, for the remark tunnel-step-ledges: a step of about 2 yalms across the tunnel. People get down from north to south only, tried in the game. E-09 asks for a red arrow, pointing south.")
a("step-h9",[1044,1111,1057,1132],"ledge-7, for the remark tunnel-step-ledges: a step of about 2 yalms across the tunnel. People get down from west to east only, tried in the game. E-09 asks for a red arrow, pointing east.")
a("west-part-one-way",[600,730,958,1118],"The west part (northwest, west and western round chamber) is closed all round by ledge-1, ledge-5 and ledge-6. That is right: people drop in over ledge-1 and leave over ledge-5 or ledge-6. It is reached, so its walls keep their full strength.",meant=True)
a("free-rocks",[617,744,1097,1239],"Fifteen closed outlines with bare paper inside, wall-1 to wall-15, are the free-standing boulders and columns people walk round. The game map has none; W-08 on the dungeon page (2026-12-30) asks for them. They are no holes or pits. The brief's 'Not floor' table still says to draw no outline there; the style guide goes before it. Their shapes are read from views from above, fitted to the surveyor's boxes, so a point may be 1 to 2 px off.")
a("rocks-in-trims",[617,744,1097,1239],"The boulders and columns removed under boulders-removed are now drawn, by W-08 on the dungeon page (2026-12-30). With them left in the trims, the traced lines would give their exact outline.",["surveyor","reviewer"])
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"wall-t2675a and wall-t55227 have data-unreached=\"1\" and are paler in the preview. wall-t2675a now ends at (611,922); its short piece east of there is the chamber's wall and went to wall-t41e24, at full strength. ledge-4 is unchanged.","changed":["wall-t2675a","wall-t55227","wall-t41e24"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 197/16, round r0 (regeneration ticket)

## Remark and finding
- **tunnel-step-ledges**: done. Three ledges cross the tunnels at G-6 (ledge-5), G-9 (ledge-6) and H-9 (ledge-7), at the places the remark gives. Each ends on both walls, and the floor is whole on both sides. At G-9 the west end is the wall's corner (857,1115), 1 px from the remark's point.
- **F002**: fixed. The hole's two walls are paler; the chamber's wall and ledge-4 keep their full strength.

## Added without a remark
- Fifteen free-standing boulders and columns, wall-1 to wall-15, as closed outlines with bare paper inside. The style guide has asked for them since 2026-12-30 (W-08 on the dungeon page, with this zone as its example). The brief still says to draw none; the style guide goes before it.

## Consequence of the ledges
- The west part of the map is now closed by ledges all round. People drop in at the western round chamber (ledge-1) and leave over ledge-5 or ledge-6. The handoff marks this as meant.

## Unchanged from the last run
- Natural floor and walls, the ledges at the three high tunnel mouths, the exit to Rolanberry Fields and the passage to 197/15.
- Left out on purpose: the bend of the east tunnel past the zone line, the thin hollows high in the walls, wall-tc9b9c and wall-t2fda5.

## Unsure
- The boulders' shapes: the height maps no longer show them, so they are read from views from above and fitted to the surveyor's boxes. A point may be 1 to 2 px off. The three columns are plain rounded shapes, as the view from above starts inside them.
- The drops check still lists 39 places with no line, the tallest 8.9 yalms. I did not check them one by one. The last run judged them to be wall feet and hollows, and only the three steps of the remark were added.
- The bend past the zone line at the east exit is left out by the zone line's position only.
""")
