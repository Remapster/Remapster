import json,sys
a=float(sys.argv[1]);out=sys.argv[2]
nf=[([205,170,308,303],[-13,6],"outer faces of the vaults over the halls, corridors and small rooms: the floor there lies at -16.5 to -15 everywhere, nobody gets onto the vaults"),
([248,304,264,312],[-12.3,6],"outer faces of the vault over the east leg of the stairs, whose steps lie at -16 to -13.5 here"),
([216,304,234,312],[-0.1,8],"outer faces of the vault over the west leg of the stairs, whose steps lie at -2.7 to 0 here")]
if len(sys.argv)>3: nf=nf[:int(sys.argv[3])]
json.dump({"format":"remapster-trim/2","trims":[{"name":"palace","why":"the one storey of halls, corridors, small rooms and the stairs in the south",
"target":[{"source":"main","level":0}],
"ops":[{"op":"cut","above":a,"why":"ceilings and the upper part of the walls, which lean in over the floor's edges from about 2.4 yalm up"}]+[{"op":"notfloor","box":b,"h":h,"why":w} for b,h,w in nf]}]},open(out,'w'),indent=1)
