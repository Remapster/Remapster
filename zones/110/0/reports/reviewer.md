# Report, review r0 of map 110/0 (Rolanberry Fields)

All 96 cells of this review were looked at. There is no new finding. F005 (two hills on their walls) is fixed. F004 (two of the three bridges in the colour of natural ground) is still open, low, for compose.

## The ticket and the remarks

- **The banner of Jeuno** (N-16) stands on the open sea east of the coast, at (1616, 603), at 80 % of its size. `svgq.py banner` calls it OK, names this place as the nearest to the exits to Jeuno, and offers none at full size.
- **partings-ledge-closed, partings-drop-arrow**: `ledge-tf6445` runs from wall to wall. One small red arrow crosses it at (579, 1297), pointing north.
- **crystal-chain-walls, crystal-ridges-as-chains**: five chains lie on the given points. The four thin walls under them are hidden. They are called wall-13 to wall-16, as compose refuses the ids of the remark.
- **The exit label of Pashhow Marshlands** (z320), changed since the last run, stands clear, and its arrow starts just past the end of the way.
- Both exits to Crawlers' Nest say which map they lead to: Map #1 in the south, Map #2 in the west.

## Routes

- Batallia Downs to the field: I-3, I-4, I-5, J-5. Open through the arches; nothing to raise.
- Lower Jeuno to the field: L-3, K-4, K-5, J-5. Open through the gate; nothing to raise.
- Sauromugue Champaign to the field: N-4, L-5, K-5, J-6. Open; the bridge's colour is F004.
- The field to Pashhow Marshlands, along the road: J-6, H-6, G-7, G-8, H-10, G-11, H-12, I-13, H-14. The road is free of trees; the way goes on south past its end.
- The road to Fountain of Promises: G-8, F-9, E-9. Open round the ends of the ledges.
- Fountain of Partings to the fields: D-11, D-10, E-10. Down only, over the red arrow. People come in from Crawlers' Nest (Map #2), as the remark says.
- The road to Dietmund's Field and Crawlers' Nest (Map #1): G-11, G-12, F-13. Open between the ledges, then the dashed way.
- The road to Brutus's Field: H-10, I-10, J-10. Open round the ends of the ledges.
- The field to Brutus's Field by the east: K-7, L-8, L-9, K-9, J-10. Open past the three single links.
- Brutus's Field to the ground behind the chain: K-10, K-11. Closed by the chain; see below.
- Rolanberry Fields [S]: the leader ends on free floor in H-6, about 20 px east of the place in the brief.

The gaps between the ledges were compared with the height map. The sharp edges end where the drawn ledges end, and smooth slopes lie between them (W-05).

## What I am unsure of

- **For an editor: the ground behind the last crystal chain** (K-10, K-11). The chain runs from rock to rock in the texture and on the game map, so this ground is closed off all round. The reachable data and the game map have it as floor, so its walls are at full strength. If nobody can get in there in the game, they should be paler (F-03).
- **The banner's J.** Its tail hangs about 9 px below the grid line at y 704. The tool measures only to the foot of the letters, so I raised nothing.
- **The bridges' colour** (F004). Compose may do it on purpose, as the way past an exit goes on from the floor before it (E-02).
- **The place of the Cavernous Maw.** The brief has it by hand and not exact, on the rock wall; I could not check it.
- **Brutus's Field** has the smallest type. It was accepted before, as little open ground is free there.
- **The ruined walls south of the gate** (I-6, J-6, J-7) are left out under W-08, as before. The rule can be read either way.

## Lines of the checks that are no findings

- `reach` names the basin of Fountain of Partings and the ground behind the chain. Both are meant, and the handoffs give the reasons.
- `lint`: the loose ends are the open ends of ledges and chains, the gates in the stone walls and the ends of the coast.
- `leaders`: the two fountain names end in their ponds, as on the game map.
- `labels`: three exit names lie on the sea, where their bridges end. Only the empty corner of the box of Brutus's Field touches the chain.
- `drops`: I looked at the long and tall ones and at the ledges, not at each of the 127 lines.
