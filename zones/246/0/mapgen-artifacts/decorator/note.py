import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='dock-names':
        e['text']+=" The S of San d'Oria and the W of Windurst touch the thin inner line of the deck in the preview. They stay, as remark ships gives the places; the stern line crosses no letter."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
s=s.replace("## Unsure\n","## Unsure\n- The S of San d'Oria and the W of Windurst touch the thin inner line of the deck. The remark **ships** gives their places, so they stay; an editor may want them a few px further along.\n")
open(p,'w').write(s)
