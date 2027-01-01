import json
p='out/labels.json'; d=json.load(open(p))
for i,a,o,c in(("warp.middle.g6",[853,811],[0,-54],"G-6"),("warp.middle.f10",[811,1237],[0,52],"F-10")):
    d["labels"].append({"id":i,"type":"door","anchor":{"map":a},"label":{"text":"Middle Delkfutt's Tower","align":"center","offset":o},
      "note":f"brief: exits table, the teleporter at {c} leads to zone 157; ticket-2026-12-31. The game map prints no name here."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write("\n")
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e["id"]=="one-name":
        e["id"]="names-on-map"; e["applies_to"]={"box":[680,390,1150,1310]}
        e["text"]="The map has three names on purpose: Third Floor, and Middle Delkfutt's Tower beside each of the two warp platforms at G-6 and F-10 (ticket-2026-12-31, N-02), type door, with no arrow and no leader. The game map does not print the two. The round room at J-8 is only a place of arrival from 157/4 and has no name; passages to 184/2 get no label (E-04)."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write("\n")
