p='out/report.md'; s=open(p).read()
a="I measured the heights through every cave mouth on the map. Only these eleven"
assert a in s
s=s.replace(a,"I measured the heights through all cave mouths but the crevasse's low way under the field (G-11), which a remark of the cartographer says was tried in the game. Of those measured, only these eleven".replace("a remark of the cartographer","the cartographer's handoff"))
s=s.replace("Meant by the remark.\n\n- The eleven","Meant by the remark.\n- The eleven")
open(p,'w').write(s)
