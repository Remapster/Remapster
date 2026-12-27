import json
t=json.load(open("out/trim.json"))
t["trims"][1]["ops"][0]["above"]=2
L=t["trims"][1]
ex=[]
for u,v0,v1 in [(177,210.8,218.6),(193,210.8,218.6),(177,245.6,253.3),(257,293.5,301.4),(241,309.4,317.4),(225,325.4,333.4)]:
    for a,b in [(0.2,5.6),(8.4,14)]:
        ex.append({"source":"main","box":[round(u+a,1),v0,round(u+b,1),v1],"h":[15,18.4]})
L["why"]="the same map with the twelve wooden lofts, two in each store chamber, about 3 yalms over the ground, and the stairs up to them"
L["target"]=[{"source":"main"}]; L["exclude"]=ex
L["ops"][0]["why"]="the rock roofs over the lofts, tunnels and chambers"
json.dump(t,open("out/trim.json","w"),indent=1)
