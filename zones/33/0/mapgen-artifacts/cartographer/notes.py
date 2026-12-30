import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='central-basin':
        e['text']=("The basin round the Celestial Capital has its shore line but no floor: nobody can get there. Its shore, wall-30 to wall-34, is pale on purpose (data-unreached, remark closed-basin-pale-shore); it turns to full strength where it meets the shores of the walked waters at the five mouths, about (827,802), (1221,802), (698,1200), (1348,1200) and (1024,1440). The floor ends there without a wall, where the game stops people in open water, and the mouths stay open. The remark also says that the same water colour as the rest makes the basin look like a way from one water to the next: keep that in mind when you colour it. The Celestial Capital, its ring and its spokes are a landmark.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; r=open(p).read()
r=r.replace("- **Central basin.** Only its shore is drawn.","- **Remark closed-basin-pale-shore: done.** wall-30 to wall-34 have `data-unreached=\"1\"` and come out at half strength in the preview. Their course and ends are unchanged, the five mouths are open, and no other line was touched. This is the only change to the drawing in this run.\n- **Central basin.** Only its shore is drawn, in pale lines.")
r=r.replace("## Unsure\n","## Unsure\n\n- The remark says the data has no floor in the basin. It has a little, on the shelves just inside the mouths and under the causeway (about 9300 of 329000 square px), and practically none of it is reached. The pale shore fits that, and no floor was added.\n- The basin is still the colour of the land in the preview. Whether it reads as closed also depends on the water colour the decorator gives it.",1)
open(p,'w').write(r)
