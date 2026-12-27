import json
S=[([269,165,390,235],[-27.9,5],"tree roots, column tops and folds of the cave wall over the halls and the tunnels between them; the floor there is at -35 to -28"),
([252,235,293,252],[-30.4,5],"folds of the cave wall and roots in the west-east tunnel; its floor is at -34 to -32"),
([252,252,269,264],[-27.1,5],"roots and wall folds over the small cave; its raised mossy shelf, up to -27, stays floor"),
([240,248,246.9,255],[-12,10],"wall folds over the sloping tunnel; floor at -22 to -15"),
([246.9,248,252,255],[-17.5,10],"wall folds over the sloping tunnel; floor at -28 to -20"),
([250,255,254,258],[-25,10],"wall fold over the sloping tunnel; floor at -31 to -29"),
([240,255,250,262],[-4.6,10],"wall folds over the sloping tunnel; floor at -14 to -5.7"),
([222,262,252,284],[-3.6,20],"wall folds and roots over the tunnels to the passage to 68/3; floor at -6 to -4"),
([238,284,252,292],[-4.6,20],"wall folds over the tunnel; floor at -9 to -6.5"),
([226,284,238,298],[-8.3,20],"wall folds over the tunnel; floor at -12 to -9"),
([190,298,238,356],[-8.9,20],"tree roots and wall folds over the round cave and the tunnels round it; floor at -12.5 to -10"),
([176,328,190,346],[-7.5,10],"wall folds over the small cave; floor at -12 to -9"),
([160,308,190,331],[18.9,40],"wall folds over the tunnel to the exit; floor at 14 to 18"),
([160,331,171,337],[15.5,40],"wall folds over the steep tunnel; floor at 6 to 14"),
([160,337,167,346],[9,40],"wall folds over the steep tunnel; floor at 0 to 7"),
([167,337,176,346],[3.5,40],"wall folds over the steep tunnel; floor at -11 to 0")]
ops=[{"op":"cut","above":3,"why":"the cave roof and everything hanging under it: vaults, roots, vines"}]+[{"op":"notfloor","box":b,"h":h,"why":w} for b,h,w in S]
json.dump({"format":"remapster-trim/2","trims":[{"name":"tunnels","why":"all caves and tunnels: one floor, nothing walkable over it","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
