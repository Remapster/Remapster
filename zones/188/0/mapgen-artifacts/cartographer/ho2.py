import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='quadrangle-pits']
h.append({"id":"quadrangle-pits","for":["decorator","reviewer"],"applies_to":{"box":[950,1066,1101,1238]},
"text":"The five openings round the Quadrangle (wall-td8cb5, wall-t2fd3c, wall-tdad63, wall-t100de, wall-tb3fdd) are pits here and filled brown, as the remark quadrangle-pits-brown asks. The original 243/0 leaves them in the colour of the land on purpose: keep this difference. compose fills them, so add no fill or tone by hand. Please keep labels and decorations off the brown."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
