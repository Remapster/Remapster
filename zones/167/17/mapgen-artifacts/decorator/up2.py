p='out/handoff.json'; s=open(p).read()
a="In the 3D view the dark paving of the channel runs through the doorways of the cross walls I looked at, and the ledge on the doorway's side stops short or is too narrow to be the way, so the channel is the way itself and no hollow beside it."
b="In the 3D view the dark paving of the channel runs through the doorways of the cross walls I looked at. The ledge on the doorway's side runs through too, but the doorways of the main tunnel lie by turns west and east and I saw no bridge, so people must cross the channel to get on: it is part of the way and no hollow beside it."
assert a in s; open(p,'w').write(s.replace(a,b))
p='out/report.md'; s=open(p).read()
a="In the 3D view its paving runs on through the doorways of the cross walls, so people walk in it to get on."
b="In the 3D view its paving runs on through the doorways of the cross walls. A ledge runs through each as well, but the doorways of the main tunnel lie by turns west and east and I saw no bridge, so people must cross the channel to get on."
assert a in s; s=s.replace(a,b).replace("The channel is the way itself, not","The channel is part of the way, not").replace("A ledge runs through each as well","The ledge on that side runs through as well")
open(p,'w').write(s)
