import json,sys
A=float(sys.argv[1])
B=[([282,162,286.5,181.5],"rock over the north tunnel, x 284 (I-5, I-6)"),
([313.5,202,318.5,213.5],"rock over the first piece of the north-east tunnel (J-6, J-7)"),
([322,193,334,197.8],"rock over the middle of the north-east tunnel (J-6)"),
([329.8,178,334,193.5],"rock over the north end of the north-east tunnel (J-6)"),
([322,233.8,334,238.6],"rock over the east tunnel (J-7)"),
([329.8,238,333.6,245.2],"rock over the south end of the east tunnel (J-7, J-8)"),
([281.5,307,286.5,318],"rock over the south tunnel (I-9, I-10)"),
([217.8,322.5,222.2,333.5],"rock over the first piece of the south-west tunnel (G-10)"),
([210,330.3,218.5,334.5],"rock over the bend of the south-west tunnel (G-10)"),
([210,334,214.5,342],"rock over the end of the south-west tunnel (G-10, G-11)"),
([233.5,299,238.5,309.5],"rock over the tunnel on the east side of the southern loop (G-9, G-10)"),
([115,233,133.5,239],"tower and gate of Castle Zvahl over the bridge to the Baileys (D-7)"),
([186.5,210.5,197.5,213.8],"rock over the way to Uleguerand Range (F-7)"),
([155.5,204.5,158.5,211.5],"rock over the north end of a crevasse (E-6, E-7)"),
([163,268.5,166.5,275.5],"rock over the south end of a crevasse (E-8, E-9)")]
d={"format":"remapster-trim/2","trims":[{"name":"field","why":"the snow field with its ledges, crevasses, tunnels and the castle bridge: all floor is one level","target":[{"source":"main","level":0}],
"tracing":{"waist_yalm":2},"ops":[{"op":"cut","above":A,"box":b,"why":w} for b,w in B]}]}
json.dump(d,open("out/trim.json","w"),indent=1)
