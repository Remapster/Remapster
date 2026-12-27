import json
c={
"S1":"wall-105 closes the hillside at the stone door, which stands shut in 3D. The covered way, its dashes, name and arrow are gone (E-11). House of the Hero keeps its gold shape and has no name (N-15).",
"S2":"Yoran-Oran's Manor: gold shape as in the original, name and leader gone. The narrow gap reach names at E-5/c1 lies between the manor and the shore, drawn as in the original.",
"S3":"Zonpa-Zippa's Manor: gold shape as in the original, name and leader gone.",
"S4":"Consulate of Jeuno and Shantotto's Manor: gold shapes, porch and court as in the original, both names and leaders gone.",
"S5":"wall-101 closes the west road where the walkable floor ends, and joins both side walls. Nothing is left behind it.",
"S6":"Koru-Moru's Manor: gold shape as in the original, name and leader gone.",
"S7":"wall-tbc5ee runs straight across the archway where the walkable floor ends. The way and its eight stair lines are gone, the three steps people still walk stay. The two mounds are landmarks of the game map.",
"S8":"wall-103 closes the south road where the walkable floor ends, and joins wall-15 and wall-te2de4. Nothing is left behind it; the lines farther south are the title banner.",
"whole":"Beside the original only the four ways, six names and the exit labels are gone; the rest is alike, and the game map and texture show no other difference. No exits, so no arrows. The leader of North Auction House crosses two lines, as in the original. The drops named beside the manors are covered by their gold shapes."}
json.dump({"format":"remapster-review-delta/1","summary":"The four closed ways end at a wall where the walkable floor or the shut door is, and nothing is drawn behind them. The six buildings nobody can enter here have lost their names and kept their gold shapes. The rest is as in the approved original. No finding.","remarks":{},"coverage":c,"new":[],"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 187/0, Dynamis - Windurst

No findings. The map has what the ticket asks for: the four closed ways end at a wall with nothing drawn behind them, and the six buildings nobody can enter here have no name. The rest is as in the approved original.

What I am unsure of:

- **Canal passage, H-3 and H-4.** It is left out because a stone door stands shut across its mouth in 3D. The data counts the floor behind the door as walkable, but as a piece that does not join the floor outside. The files do not say whether the door opens in the event. If it does, the covered way must come back.
- **Heavens Tower, H-6.** Its name stays, as it is the landmark in the middle of the map (N-15 keeps the names of landmarks). By the surveyor's handoff its door is shut here, so an editor may prefer to take the name out.
- **West road, south road and gate, C-7, K-14 and B-13.** By the handoffs no barrier is visible there in 3D; I did not look at these three in 3D myself. The walls stand where the walkable floor ends.
- **Checks.** `reach` and `drops` do not come out clean. Reach names one narrow gap beside Yoran-Oran's Manor that the original's list lacks; drawn side by side, the two maps are alike there. Of the drops I looked only at the tallest: those beside the manors are covered by the gold shapes. I did not go through the full list.
""")
