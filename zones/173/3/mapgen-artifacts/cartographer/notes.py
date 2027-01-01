import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pits':
        e['id']='hollow-ponds'
        e['text']=("The four deep hollows near x 1280 (ledge-1 to ledge-4) hold water: they are ponds, no pits (remark hollows-with-water, W-12). "
          "This takes back the older handoff \"pits\", which called them dry pits with data-pit. Each is one closed wall line without a mark, with no floor inside; its outer side is the cave wall there, and the tunnel walls end on it. compose adds no fill any more. "
          "Decorator: fill each with the pond colour, rm-f-pond (S-03), on the points of its line, so that no strip stays open beside it; no edge of your own and no red arrow. "
          "The floor data has deep water at the bottom of all four, about 5 yalms under the floor. The texture, the 3D view and the game's map do not show it: that says nothing against it. "
          "The two small patches of the same water north and south of them, at (1286,845) and (1274,1075), lie under the rock and are left out.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
