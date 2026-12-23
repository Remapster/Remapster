import json
exec(open('scratch/mk.py').read().replace("json.dump","0 and json.dump"))
b,p=t['layers']
term=[];cab=[]
for n in "NS":
  for d in (0,51.2):
    nm=("north" if n=="N" else "south")+("-west" if d==0 else "-east")
    y=(203.5,225.8) if n=="N" else (286.2,308.5)
    term.append(nf([round(236+d,1),y[0],round(262+d,1),y[1]],[-7,-1],f"{nm} terminal rooms and their passages: counters, ceiling slabs and door heads at -7 to -2 yalms; the floor is at -8 and lower"))
    c=[244.5+d,142.5,254.7+d,156.2] if n=="N" else [242.9+d,355.8,253.1+d,369.5]
    cab.append({"op":"drop","box":[round(v,1) for v in c],"h":[-14,5],"why":f"{nm} dock: the airship's cabin (note airship-decks); the pit stays open"})
b['ops']+=[{"op":"drop","box":[224,120,330,227],"h":[-60,30],"why":"the north terminal rooms and docks, a storey lower: the port layer shows them"},
 {"op":"drop","box":[224,286,330,392],"h":[-60,30],"why":"the south terminal rooms and docks, a storey lower: the port layer shows them"}]
p['ops']+=term+cab+[nf([247.5,254,258.4,264.5],[-6.7,-1],"shop under the bridge (sub-area 469): shelves, crates and the roof of its stall"),
 {"op":"drop","ids":["0:46","0:47","0:48","0:49"],"why":"the deck of Harbor Bridge over the storey below"},
 {"op":"drop","box":[0,0,224,512],"h":[-60,200],"why":"the tower, the ways to Qufim Island and Lower Jeuno, and the ring wall: the bridge layer shows them"}]
json.dump(t,open('out/trim.json','w'),indent=1)
g=[l.split()[0] for l in open('scratch/gawa.txt')]
b['ops'][1]["box"]=[224,120,330,240.3]; b['ops'][2]["box"]=[224,271.7,330,392]
b['ops'][1]["why"]=b['ops'][2]["why"]="the Air Travel Agency halls, terminal rooms and docks of this side, a storey lower: the port layer shows them"
fac={"op":"drop","ids":g,"why":"the outer walls and flat roofs of the halls and terminal rooms, and the clock tower on the south side"}
b['ops'].append(fac); p['ops'].append(fac)
for dx in (0,51.2):
  for y in ((240,246),(266.2,272)):
    p['target'].append({"source":"main","box":[236+dx,y[0],262+dx,y[1]],"h":[-13,0.3]})
json.dump(t,open('out/trim.json','w'),indent=1)
p['ops'].append({"op":"drop","box":[324.5,225,512,290],"h":[-60,200],"why":"the bridge's east end and its gate towards Sauromugue Champaign: nothing of the port storey lies under it, and the bridge layer shows it"})
json.dump(t,open('out/trim.json','w'),indent=1)
