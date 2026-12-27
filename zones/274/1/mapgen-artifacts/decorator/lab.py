import json
note="brief: central-shaft, the platform (mesh me1_elv01) is most likely a lift; the text is that of rule E-10. The game map prints no name. On the paper beside the way, as it reads badly on the dark shaft."
L=[]
for n,a,c in [("north",(1120,803),(1177,768)),("east",(1181,864),(1246,892)),("south",(1120,925),(1177,980)),("west",(1059,864),(994,892))]:
    L.append({"id":"elevator."+n,"type":"door","anchor":{"map":list(a)},"label":{"text":"Elevator","offset":[c[0]-a[0],c[1]-a[1]],"align":"center","valign":"middle"},"note":note})
json.dump({"units":"px","labels":L},open("out/labels.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="elevator-label": e["text"]="The game map prints no name at the shaft. The labels Elevator follow rule E-10 for the four platforms, which the brief takes for lifts from their mesh name and the markers. Each stands on the paper beside its platform's way, as the text reads badly on the dark shaft."; e["applies_to"]["box"]=[945,750,1295,1000]
json.dump(h,open("out/handoff.json","w"),indent=1)
p="out/report.md";s=open(p).read().replace('The only label is "Elevator" in the shaft (E-10).','The only labels are "Elevator", one at each of the four platforms of the shaft (E-10).');open(p,"w").write(s)
