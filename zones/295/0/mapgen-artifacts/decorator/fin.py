import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='dynamis-names-gone']
h.append({"applies_to":{"box":[1037,1005,1679,1212]},"for":["reviewer"],"id":"dynamis-names-gone","text":"The original 234/0 names two ways into Dynamis, Dynamis - Bastok at (1415, 1042) and Dynamis - Bastok [D] at (1124, 1208). Both names are left out here on purpose (F002): this map is that Dynamis itself, and its table of exits and its markers have nothing at either place. If a later run copies them from the original again, they have to go again."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
json.dump([{"id":"F002","reply":"fixed","text":"Both labels are out of labels.json, with their leaders. Checked first: the brief's table of exits has only Bastok Mines at (991, 1224), its one marker is dynamis_threshold there, and nothing is listed at (1124, 1208) or (1415, 1042). teleport.bastok-mines is unchanged. The decor had nothing that belonged to the two names.","changed":["door.dynamis_d","door.dynamis"]}],open('out/replies.json','w'),indent=2)
