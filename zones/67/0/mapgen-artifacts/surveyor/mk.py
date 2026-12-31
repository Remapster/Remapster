import json
w="the west tunnel's roof, here with its floor at %s: it climbs over floor nobody reaches, which a cut over the floor does not follow"
S=[([176,284,220,293],-5.3,"-8.9 to -8"),([176,293,220,305],-3.4,"-8 to -6.2"),([176,305,220,317],-1,"-6.2 to -3.9"),
([176,317,220,328],1.2,"-3.9 to -1.8"),([176,328,220,351],3.2,"-1.8 to 0.4"),([176,351,202,361],1,"-3.9 to -1.4"),
([176,361,208,382],-2.8,"-6.8 to -3.7"),([208,351,220,382],-4.8,"-8.8 to -7")]
ops=[{"op":"cut","above":3,"box":b,"why":y} for b,y in (([0,0,512,284],"the cave roof over the halls and tunnels"),([220,284,512,512],"the roof of the south tunnels, and the trees, platforms and upper rim over the round arena"),([0,382,220,512],"branches south of the west tunnel"))]
ops+=[{"op":"cut","h":h,"box":b,"why":w%f} for b,h,f in S]
json.dump({"format":"remapster-trim/2","trims":[{"name":"sepulcher","why":"the only floor: the halls and tunnels, and the arena south of them","target":[{"source":"main","level":0}],"ops":ops}]},open('out/trim.json','w'),indent=1)
