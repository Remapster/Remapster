import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='valley-one-arrow':
        e['id']='valley-two-arrows'; e['for']=['reviewer','cartographer']; e['applies_to']={'box':[1210,1150,1350,1220]}
        e['text']=("Both exits to the Valley of Sorrows share one name (E-05), at the north tunnel. The beach tunnel has its own arrow, as the remark valley-arrow-beach-tunnel asks: "
          "the label exit.zone_line:z354 has an empty text on purpose and holds only the arrow. The ids are crosswise: z352 stands at the north tunnel, z354 at the beach tunnel; both link to zone 128. "
          "The arrow runs east from (1252, 1200) as the tunnel does. The coast wall-38 is only about 20 px past the tunnel's end, so the shaft crosses it at about (1269, 1200) and the head lies on the sea, clear of the line. "
          "The data has no coast there; if the crossing reads badly, the coast would have to lie farther east.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
