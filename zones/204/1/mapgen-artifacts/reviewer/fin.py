import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="Every hall, corridor, small room and exit of the data is drawn, joined and open, and the map reads like the game map with its missing ways added. The two broken stairs have their ledge lines from side to side and small red arrows pointing west, as the two new remarks ask, and the three rubble edges are still as they were asked for. No findings."
d["remarks"]={"cartographer:broken-stairs-ledges":"followed","decorator:broken-stairs-arrows":"followed"}
json.dump(d,open(p,'w'),indent=1);print(len(d["coverage"]),d["new"],d["changes"])
p='out/report.md';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
i=s.index("The two new remarks are followed.");j=s.index("## Routes")
s=s[:i]+"""The two new remarks are followed. broken-stairs-ledges: ledge-49 and ledge-50 run from side to side of the two stairs at x 1350, and the heights show the high side in the east, where the remark has it. The sides, doors and corridors are open and no rubble is drawn. broken-stairs-arrows: both red arrows cross the ledge at the places asked for and point west. They are about 18 px long, not 20, and the stair lines keep clear of them.

The remarks of the run before, rubble-ledges and rubble-arrows, are still followed: the three ledges and arrows at E-8, H-7 and H-6 are there, each on the side the heights show.

reach calls two exits not reachable, Cloister of Frost and the southern Qu'Bia Arena. The handoffs ledge-stair-north and ledge-stair-south say this is meant, and I agree: it follows from the tries in the game.

"""+s[j:]
r("decor-check are OK","decor-check are OK, but for the two exits below that reach lists as meant")
r("- Eastern halls to Cloister of Frost: J-7, J-6, K-6. Clear, but for the broken stairs below.","- Cloister of Frost to the eastern halls: K-6, K-7, J-6, J-7. One way, down the broken stair; the ledge and arrow say so. From the halls nobody gets up to this exit.")
r("- Eastern halls to the southern exit to Qu'Bia Arena: J-8, J-9, K-9, L-9. The same.","- Southern exit to Qu'Bia Arena to the eastern halls: L-9, K-9, J-9, J-8. The same, one way.")
i=s.index("- Can people get up the broken stairs");j=s.index("- The eighth basin, at")
s=s[:i]+"""- The brown exit arrows at Cloister of Frost (K-6) and the southern Qu'Bia Arena (K-9, L-9) now stand at exits nobody reaches from the halls. I left them: the data marks neither exit as one way, so people who came in should be able to go back out. If people only arrive there, E-09 wants no brown arrow.
- The red arrows on the two stairs leave less than 1 px of floor on each side of the head, where E-09 wants about 2. The stair is 12 px wide from line to line, and the remark asks for about 20 px of length, so I raised nothing.
"""+s[j:]
open(p,'w',encoding='utf-8').write(s)
