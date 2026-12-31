import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ship reads well: rim, decks, stairs, hold and cabin follow the height map, and every deck people walk is joined to the next. The floor tones do not show the levels: only the small bow platform is lighter, while the foredeck, main deck and hold, about 8 yalms apart each, share one tone."
d['new']=[
{"role":"cartographer","cell":"H-7","box":[939,663,1109,1386],"ids":["floor-1","floor-4","floor-8","floor-13"],"severity":"medium","category":"readability",
"title":"Decks 8 yalms apart have one tone, a 1.4 yalm platform has its own",
"text":"The height map has the hold's floor at 14.5 yalm, the main deck at 22, the cabin at 26, the foredeck at 31 and the bow platform (998,663 to 1050,772) at about 32.5. On the finished map the first four all have the plain colour #f1daa4, and only the bow platform is lighter (#f5e5bf). So the platform looks like the one high place on the ship, and nothing but the stairs says that the foredeck lies above the main deck and the hold below it (H-01, H-02). No heights are set: mg tone runs the scale from -37.4 to 82.6 yalm, far wider than the ship's 14.5 to 32.5. Set the three heights with mg tone to fit the ship, the main floor staying at the main deck. Right looks like this: hold darker than the main deck, foredeck lighter, and the bow platform in the foredeck's tone or hardly lighter. Look at a preview, as the foredeck joins the main deck by stairs. Also in: H-5, H-6, H-9, H-10, H-12."},
{"role":"decorator","cell":"H-6/c1","box":[1006,700,1042,766],"ids":["bowsprit"],"severity":"low","category":"correctness",
"title":"The bowsprit ends about 50 px short",
"text":"The bowsprit is drawn from y 422 to y 712. The data's piece for the spar runs from y 421 to y 766, and mg view from the west (from 700,640, yaw 90) shows its foot at about y 763, over the south end of the bow platform. Let it run on to there; the ledge round the platform stays as it is."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
