import json
p='out/handoff.json'; H=json.load(open(p))
H=[h for h in H if h['id'] not in('outpost-plateau-closed','west-terrace-closed','plateau-ramps')]
D=['decorator','reviewer']
H.append({"id":"raised-grounds-bare-paper","for":D,"applies_to":{"box":[655,996,1145,1335]},"text":"Four raised grounds are closed all round and have bare paper inside, by the remarks raised-grounds-bare and raised-ground-gaps-closed: the plateau south-west of the Outpost (ledge-2), the one south of it (ledge-t8a06a to ledge-1), the ground west of the road (ledge-ta08ec, ledge-3) and the terrace at F-8 (ledge-301). The missing floor is meant. The hill's own line behind each ledge stays at full strength, with paper on both sides. The trees on them stay. Nobody gets up there, so they need no red arrow, and there are no ramps."})
for h in H:
    if h['id']=='crystal-ridges-rock': h['text']="Two more ridges of pale crystal: ledge-6, now one straight line from (1488,909) to (1545,848), and the spike on the hill's south edge at (1277,1285). The chain at L-7 goes exactly over ledge-6 (ridge-ledge-under-chain). The strip behind ledge-6 is out of reach, so its outer wall, wall-300, is pale."
    if h['id']=='southeast-bank':
        h['for']=D+['editor']
        h['text']="ledge-300 is a drop of about 4 yalms, the high ground south of it. The other bank has no line, as the remark southeast-bank-ledge asks. The simulated walker does not reach the high ground west of the river, but the floor data has a narrow crossing to it at about (1265,1452). It stays floor, as the remark asks. For the editor: can people cross there in the game? If not, it is raised ground nobody gets onto, like the four at F-8 to H-10 (F-05)."
json.dump(H,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Jugner Forest, 104/0, round r0

A run for a regeneration ticket. No findings were open; three remarks were new, all by Bev. I changed only what they name.

## The new remarks
- raised-ground-gaps-closed: done. The four gaps are closed with straight pieces, each as the new end of the ledge before it: ledge-ta08ec, ledge-t8a06a, ledge-tc9679 and ledge-t9022c.
- raised-grounds-bare: done. The floor is gone from all four raised grounds, up to their ledges. Apart from the four closed gaps, no line there moved.
- ridge-ledge-under-chain: done. ledge-6 is one straight line from 1488,909 to 1545,848. wall-tefd77 and wall-300 meet it at 1488,909, and the floor's corner moved with them. Its upper end is 1 px from the end of wall-300 and wall-301 at 1545,849, as the remark gives both points; in the preview they join.

## The nine older remarks
They were done in the run of 2026-12-30 and stay so, but for the points that the new ones replace. In crystal-chain-walls the line has the id wall-302, as compose refuses chain-wall-1.

## Left as it was, on purpose
- Crossings are drawn wider than they are; two logs side by side at 1176,1200 are drawn as one crossing.
- The wooden posts before Davoi and small round things in Spore Hollow have no lines.
- `finish` still names loose ends (the trail banks, the rock steps and the crystal ridge at J-9, which end in the open), the exit to King Ranperre's Tomb, two unreached islands by the lake, and 208 drops with no line. I did not go through those drops again one by one.

## Unsure
- The high bank at J-11, south of ledge-300 and west of the river, is now the only large raised ground with floor that the simulated walker does not reach. The remark southeast-bank-ledge keeps its floor, and the floor data has a narrow crossing to it at about 1265,1452. If people cannot cross there in the game, F-05 would have bare paper there too.
- The valley to King Ranperre's Tomb is closed by rocks in the data and open on the game map. I followed the data, so `reach` calls that exit cut off.
- The north edge of the ground beyond the lake is partly placed by eye.
- The game map draws none of the trail's banks (ledge-302 to ledge-322). They follow W-05; an editor may find them too much.
- The direction of the exit to La Theine Plateau in exits.json looks wrong (0, should be 180).
''')
