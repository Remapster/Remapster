import json
S=[("F-10",[159,295,218,336],-27.95),("D-9",[121,273,152,303],-27.95),("I-11",[281,337,319,370],-103.95),
("K-11",[327,335,360,360],-47.95),("L-9",[383,265,409,296],24.05),("H-10",[249,311,271,335],-83.95),("G-11",[207,337,231,359],-55.95),
("E-9",[161,273,187,297],12.05),("C-8",[102,233,119,255],36.05),("L-10",[393,303,407,319],-3.95),("E-8",[145,247,159,263],0.05),
("F-9",[193,286,209,303],-7.95),("L-11",[393,337,415,360],-55.95),("K-10",[361,320,383,343],-23.95),("J-11",[303,351,319,370],-83.95),("J-10",[313,329,327,343],-35.95)]
ops=[{"op":"notfloor","box":b,"h":[round(h-.25,2),round(h+.25,2)],"why":f"flat collision slab inside the rock of the island at {n}, 4 to 8 yalms under its grass: no mesh, out past the visible edge, nobody gets there"} for n,b,h in S]
json.dump({"format":"remapster-trim/2","trims":[{"name":"islands","why":"the central land and the floating islands around it, from above","target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
