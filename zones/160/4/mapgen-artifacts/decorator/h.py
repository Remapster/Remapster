import json
p='out/handoff.json'; h=json.load(open(p))
i=next(k for k,e in enumerate(h) if e['id']=='no-water')
h[i]={"id":"south-west-pond","for":["reviewer"],"applies_to":{"box":[803,918,864,990]},
"text":"The deep water of the floor data is drawn as a pond (water.pond, rm-f-pond), by remark ticket-2026-12-31 and W-12. This replaces the earlier handoff no-water. The 3D view shows dark gravel and the game map plain ground; by W-12 neither counts here. The pond has no edge line of the decorator's: the cartographer's closed line wall-1 is its edge, and the fill follows its points. The hollow is shallow on the chamber side: the height map has the floor there at -6.9 to -7.1, the brief has the water at -7.0 to -7.4. The brief gives 1.2 yalms under the floor beside it. No arrow: it is a pond, no ledge people drop from."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
