import json
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
B=["decorator","reviewer"]
d['gutter']['text']="The gutter in the small hall holds water: it is a pond and no pit (W-12, remark hollows-with-water). Decorator: fill the closed line wall-tddc9e with the pond colour, rm-f-pond (S-03), right up to the line. It has no floor inside and no pit mark any more. This takes back what older handoffs, the surveyor's gutter-hall and the cartographer's gutter of 2026-12-27, say about a dry gutter or a pit there; that the 3D view shows bare ground says nothing against it. People go round it by the slabs north and west of it. Its two short ends behind those slabs, at (507, 476) and (483, 515), are water by the data too, but only about 6 px of each lies in the hall, so they are left out (W-07, W-08). The three square grates are flat floor."
d['channel']['text']="The channel along the southern tunnels is water now, no longer dry: the brief lists it under 'Hollows with water' (W-12). Its bed is cut out of floor-5 and floor-4. Decorator: fill it with rm-f-pond (S-03) as one shape, between ledge-2 to ledge-6 and the two light lines across its ends, ledge-7 and ledge-8; at the three dead ends it reaches the tunnel's end wall. This takes back the older channel handoffs that call it dry or open. The 3D view and the game map show no water there, which is a known difference."
d['channel']['applies_to']['box']=[812,868,1216,1300]
d['channel-walkway']['text']="The walkway in the corner between the west and south dead ends touches the rest only across the water of the channel, so the check calls it an island. It is no mistake."
d['channel-steps']['text']="Steps lead down into the channel at its east end, about (1208, 1280) to (1216, 1280), and in the round hall's south-east doorway, about (878, 880). They are the way into the water."
d['channel-steps']['for']=B
d['rope-ladder']['text']="ledge-1, between the two door jambs from (769, 777) to (777, 769), is the 6 yalm drop from the tunnel to the round hall. A rope ladder hangs there on the hall's side, at about (774, 774), so the doorway is a way and not a wall. It needs a ladder sign to make sense. That people can climb it is not proven by the data."
h.append({"id":"channel-is-the-way","for":B,"meant":True,"applies_to":{"box":[750,750,1024,1170]},"text":"The round hall and the entrance hall are joined only through the water of the channel: no walkway beside it runs the whole way. So the check calls the round hall with its walkways an island. It is no mistake: steps lead into the water at both ends, and the shore there, ledge-7 and ledge-8, is the light line for places where people walk in (S-04). Keep both ends free of anything that would make the way look shut."})
h.append({"id":"channel-water-ask","for":["editor"],"applies_to":{"box":[812,868,1216,1300]},"text":"Remark hollows-with-water names only the basin at D-4. The brief's table lists the channel of the southern tunnels by the same data (deep water, terrain 9, 1.1 yalm under the walkways), so it is drawn as water too. It was not named as looked at in the game. Is there water in it, and do people walk through it?"})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"There is one ledge now, ledge-1, from (769, 777) to (777, 769) between the jambs. wall-3 and wall-4 are gone: the hall's walls turn in at the jambs and end on the ledge. The tunnel's walls and floor run up to the same two points, and no floor shows behind the jambs.","changed":["ledge-1","wall-3","wall-4","wall-t729f0","wall-t627cc","wall-t7ddd5","wall-tb95c8","floor-1","floor-4"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Cartographer, round r0, map 27/1

A run for a regeneration ticket. I went on from the drawing as it was and changed three places.

## Remark and finding

- **hollows-with-water**: done. The line round the basin at D-4 (wall-tddc9e) has no pit mark any more. It keeps its place and size, with no floor inside. The handoff asks the decorator for the pond colour and takes back the dry pit.
- **F001**: fixed. One ledge between the two jambs of the rope-ladder doorway, no floor behind them, and the tunnel floor reaches the ledge.

## Changed beyond the remark

- **Channel in the southern tunnels: now water.** The remark names only the basin at D-4, but the brief lists the channel under "Hollows with water" too, and W-12 wants each of those as a pond. Its bed is cut out of the floor. Its side lines did not move.
- The channel is the only way between the round hall and the entrance hall, with steps down into it at both ends. The shore at those two ends is therefore a light line (S-04).

## Left out on purpose

- The gutter's two short ends at (507, 476) and (483, 515). The brief lists them as water, but only about 6 px of each lies in the hall.
- As before: the stone beams, the door lintels, the cornice over the gate, the low pipes and the small cave past the exit.

## Checks

- `reach`: the exit is reachable and the ways to 27/2 are drawn. Two islands are marked as meant: the round hall with its walkways, joined only through the water, and the walkway in the corner of the dead ends.
- `lint`: four free ends, all meant: the two blocks by the gate and the two low walls in the round hall.
- `doors` and `drops`: nothing.

## Unsure

- **Water in the channel.** It rests on the floor data. The 3D view and the game map show none, and nobody has said they looked at it in the game. The handoff asks the editor.
- **Walking through it.** The data calls the water deep. I take it that people wade, as there is no other way and steps lead in.
- **Rope ladder.** I have no proof that people can climb it.
""")
