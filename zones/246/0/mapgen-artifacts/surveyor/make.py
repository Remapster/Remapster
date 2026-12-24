import json
ships=[(237.4,142,262.6,166.5,474),(288.6,142,313.8,166.5,477),(235.1,345.5,260.2,369.8,475),(286.3,345.5,311.4,369.8,476)]
scen=[{"op":"scenery","box":[a,b,c,d],"h":[-13,-3],"why":f"docked airship: cabin {s} and its deck, a vehicle and not floor of the port (airship-decks); the pit stays open"} for a,b,c,d,s in ships]
cabins=[{"op":"drop","box":[a,b,c,d],"h":[-13,-3],"why":f"cabin {s} of the docked airship, taken out of the picture (airship-decks)"} for a,b,c,d,s in ships]
canopy={"op":"notfloor","names":["hiyoke"],"why":"cloth canopies over the four gangway platforms, no floor"}
nf=[]
cuts=[]
for ids,b in (((470,495),(236,209.4,261.6,225.7)),((473,498),(287.2,209.4,312.8,225.7)),((496,471),(236,286.2,261.6,302.6)),((497,472),(287.2,286.2,312.8,302.6))):
    nf.append({"op":"notfloor","box":list(b),"h":[-4.8,-2.4],"why":f"cornice under the vault of terminal rooms {ids[0]} and {ids[1]}, over their walls; the room's floor is at -8"})
    cuts.append({"op":"cut","h":-5.5,"box":list(b),"why":f"vault, cornice and wall tops of terminal rooms {ids[0]} and {ids[1]} (terminal-rooms); the counters at -6.9 stay"})
rooms=[e for e in ("sa468","sa469","sa470","sa471","sa472","sa473","sa495","sa496","sa497","sa498")]
over=[{"source":"main","level":0,"box":b,"h":[-1,1]} for b in ([247.6,250.9,259.4,264.4],[290.4,249.4,312.2,262.6])]
port={"name":"port","why":"the lower storey: halls, terminal rooms, docks and the shops under the bridge, with the deck where nothing lies below it",
"target":[{"source":"main","level":0}]+[{"source":r} for r in rooms],"exclude":over,
"ops":[{"op":"cut","above":3,"why":"roofs, glass domes, arcades and the bridge deck over the street below it"},
{"op":"cut","h":-4.5,"box":[290.4,249.4,312.2,262.6],"why":"bridge deck and ceiling over room 468"},
{"op":"cut","h":-4.5,"box":[247.6,252,259.4,264.4],"why":"bridge deck and ceiling over room 469"}]+cuts+scen+cabins+[canopy]+nf}
corr=[{"source":"main","level":0,"box":b,"h":[-13,-6]} for b in ([240,197.4,309,203],[240,309,309,315])]
bridge={"name":"bridge","why":"Harbor Bridge whole, over the street and shops below it, and the dock rims over the way to the gangways",
"target":[{"source":"main","level":1},{"source":"main","level":0}]+[{"source":r} for r in rooms[2:]],
"exclude":corr+[{"source":"main","level":0,"box":[257,248,292,265],"h":[-9,-1.5]}],
"ops":[{"op":"cut","above":3,"why":"roofs, domes, arcades and the canopies over the stairs"},{"op":"keep","names":["way02","way03"],"why":"the bridge deck, also over the edges of the stairs"}]+cuts+scen+cabins+[{"op":"drop","names":["hiyoke"],"why":"cloth canopies over the gangway platforms, no floor"}]}
json.dump({"format":"remapster-trim/2","trims":[port,bridge]},open("out/trim.json","w"),indent=1)
