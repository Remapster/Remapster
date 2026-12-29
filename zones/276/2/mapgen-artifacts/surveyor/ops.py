import json
t=json.load(open("out/trim.json"));o=t["trims"][0]["ops"]
D=[("_7oc",[340.3,241.8,342.4,258.2],-86),("_7o1",[179,184.2,219,187.4],-96.5),("_7o0",[349.4,173,352.2,213],-96.5),("_7o2",[189.4,318,192.2,358],-86.5),("_7o3",[323,344.8,363,347.6],-86.5)]
o+= [{"op":"cut","h":h,"box":b,"why":"lintel and wall over door %s and the passage it closes"%n} for n,b,h in D]
o.append({"op":"drop","names":["me3_dr_ktdr_h","me3_dr_kkdr_h"],"why":"the leaves of the five doors, which stand on the floor of the doorway"})
json.dump(t,open("out/trim.json","w"),indent=1)
