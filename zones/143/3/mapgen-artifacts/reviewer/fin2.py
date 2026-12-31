import json
p='out/review-delta.json'; d=json.load(open(p))
d['new'].insert(0,{"role":"cartographer","cell":"I-8/d4","box":[1170,1076,1196,1083],"ids":["floor-6","wall-t4242b","wall-t50337","wall-tb2fc5","wall-13"],
"severity":"medium","category":"wrong","title":"Two tunnel mouths on the south bank look open, but a rock face and an unseen wall close them",
"text":"Also in: G-8, box (914, 1076) to (940, 1083). The tunnel at x 1184 and the corridor at x 928 open onto the canal's south bank with no line, so the map promises a way between tunnel and bank. There is none: stops.geojson has an unseen wall across each mouth that stops people both ways, from (1170, 1079) by (1184, 1076) to (1195, 1080), and from (914, 1079) by (928, 1076) to (939, 1080). It stands on a rock face: the tunnel floor ends at about 31.5 yalm and the bank before it lies at about 29.6, 1.9 yalm lower. mg view from (1184, 1055), yaw 180, height 34, shows the face from side to side, with no steps or slope. The brief lists both faces under its barriers, and svgq.py drops misses them because the height map has a gap there. Right: one natural ledge line across each mouth along that wall, ending on the bank's rear wall on both sides (W-05; the exception for a shelf along the foot of a wall does not fit, as this one lies across a way). No red arrow, as nobody gets through either way. The floor stays on both sides. The tunnels keep their other ways in, by the links at y 1120 in G-9 and at about y 1116 between I-9 and J-9. The game map draws both mouths open. The three mouths at the bridges stay open: people walk on over the deck there."})
c=d['coverage']
c['G-8']="the west tunnels run into one another and into the hall corridor; the corridor mouth at x 928 looks open to the south bank but is closed by a rock face (raised with I-8)"
c['I-8']="gate wall-32 at x 1216 closes the way to J-8; Elevator name and leader as accepted in F003; the tunnel mouth at x 1184 looks open to the south bank but is closed by a rock face (raised)"
d['summary']="All four changes this run is for are on the map: the six shut gates, the three closed tunnel ends, the closed east rockfall and the pale north half of the gallery. Every hall can still be reached. One medium finding: two tunnel mouths on the canal's south bank look open, though a rock face and an unseen wall close them. One low: the shelf in the south-west cave has a gap in its ledge."
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
sub("One new finding, low, for the cartographer: the ledge","Two new findings for the cartographer. Medium: the tunnel mouths at (1184, 1080) and (928, 1080) on the canal's south bank look open, but a rock face of about 1.9 yalm and an unseen wall close both. Earlier reviews, mine too, let them pass. Low: the ledge")
sub("the way round by G-9 is open. In the cave","the way round by G-9 is open. The mouth at (928, 1080) looks like a way from the bank and is none: raised. In the cave")
sub("- Canal to the two south-east caves: I-9, J-9. Clear.","- Canal to the two south-east caves: J-8, J-9, I-9. The way goes by the bridge at x 1248 and the link between J-9 and I-9. The mouth at (1184, 1080) looks like a second way and is none: raised.")
sub("## The tools' lines","""- **The canal's banks.** They lie about 1.9 yalm below the tunnel mouths, and at the bridge at x 1120 railings stand on both sides. The simulated walker still counts most of the banks as reached, and I could not see where people get down. If nobody can, F-03 would ask for paler lines there. Not raised: only a try in the game settles it.

## The tools' lines""")
open('out/report.md','w').write(r)
