import json
p='out/handoff.json'
h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='decor-pits':
        h[i]={"applies_to":{"box":[1694,898,1750,1008]},"for":["reviewer"],"id":"decor-ponds-east","text":"The two hollows at the east end, M-7 and N-8, are ponds now, as the cartographer's remark hollows-with-water and handoff stream-openings say (W-12). water.pond-north and water.pond-south fill them with the pond colour, rm-f-pond (S-03), on the same points as the lines wall-5 and wall-t3089e, which are their edges. No edge or red arrow of mine. This takes back what finding F005 and my older handoff decor-pits said about dry pits. The 3D view and the game's map show no water there; the floor data does. The bit of water at (1720, 1020) lies behind the wall and is left out, as the cartographer says."}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
