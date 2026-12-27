import json
t=json.load(open("out/trim.json"))
G=t["trims"][0]["ops"]
if len(G)==2:
    for b in ([233,229,236,235],[212.4,245,215.4,251],[261,244.5,267,247.4],[245.4,264.6,251,267.6],[282,264.5,286,268.6]):
        G.append({"op":"notfloor","box":b,"h":[24,36],"why":"a ledge in the cavern's rock wall over the way, 9 yalms or more over the floor: nobody can reach it, and it hides the way below"})
json.dump(t,open("out/trim.json","w"),indent=1)
