import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='shaft-beams')
e['text']="The three light bars over each pit are the beams that run on from three of the five supports to the ring. They are as wide as the cartographer's supports and have the same paper colour, because nobody walks on them. Their edges are the thinner decoration line, so they read as scenery and not as a way across. In 3D they are part of tall supports that rise past the ring. The other two supports of each shaft have no beam to the ring, so none is drawn there."
json.dump(h,open(p,'w'),indent=2)
p='out/report.md'; s=open(p).read()
s=s.replace("round r0","round r1",1).replace("There were no findings and no feedback to answer.","There were no findings and no feedback to answer.\n\n**Changed in r1**: the cartographer now draws the five supports across the rim of each shaft. The three beams over each pit are moved and widened by 1 to 2 px, so that they run on from those supports edge to edge. Nothing else changed.")
s=s.replace("the three supports that carry it across the pit","the three beams that run from the supports to it across the pit")
open(p,'w').write(s)
