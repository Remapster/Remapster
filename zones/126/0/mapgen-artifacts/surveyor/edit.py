import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pit':
        e['text']=("The dark hole at (252, 236) is a water hole, not an open shaft: the data has a water surface in it at 17.3 yalm, 2 to 4 under the rim, over a bottom at about 5. The game map fills it with the colour of the sea. "
          "So I read it as water, as F005 settled it, and not as a case for the pit fill of W-12. This corrects my earlier note that the data has no water there. "
          "White ice floes lie on the water in its east half, from about (251.5, 234.5) to (254.5, 237). The walkable data joins them to the east bank, so by the data people can step onto them; nobody tried it in the game. The water in F005 covers them.")
    if e['id']=='terrain-ends':
        e['text']+=" None of these blanks is a pit or shaft, nor are the round holes the great wall leaves in field."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
