import json
p='out/labels.json'; d=json.load(open(p))
A="Air\nTravel\nAgency"
S={"agency.north":("region",[1097.5,896],A,None),"agency.south":("region",[1097.5,1152],A,None),
"dock.sandoria":("place",[994,600],"San d'Oria",-90),"dock.kazham":("place",[1194,640],"Kazham",-90),
"dock.bastok":("place",[990,1433],"Bastok",-90),"dock.windurst":("place",[1194,1440],"Windurst",-90)}
for l in d["labels"]:
    if l["id"] in S:
        t,a,x,r=S[l["id"]]
        l["type"]=t; l["anchor"]={"map":a}
        l["label"]={"align":"center","offset":[0,0],"text":x,"valign":"middle"}
        if r: l["label"]["rotate"]=r
        l["note"]=l["note"].split(";")[0]+"; size, place and line breaks as given in labels-larger-again"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write("\n")
