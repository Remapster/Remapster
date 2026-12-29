import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The finished map has not changed. The central land stays as floor: it is land of this map and not of 30/1, so the reason F007 gives does not hold. "
 "That the game's data has no walkable floor there is a question of its own, now raised for data. Beside it only the dark dots where pale lines meet are open.")
d['coverage']['L-9']="island L-9 and the edge of floor-5 unchanged, clean"
d['coverage']['L-10']="islands K-10 and L-10 unchanged, clean"
d['changes']=[
 {"id":"F005","status":"open","why":"compose has not changed: the dark dots still show at L-7, L-8, I-9 and K-10. A blemish for the editors to decide on."},
 {"id":"F007","status":"accepted","why":"The refusal is right. I measured the 0 % too, but in the 3D the land at floor-1 to floor-5 belongs to 30/2: from above, --of 2 shows it and --of 1 shows nothing at these places. 30/1 has a land of its own of much the same shape farther north, and --of zone shows both. So no floor is on two maps, and Z-02 does not apply. What speaks for floor here: home point 1 (1110, 1183) lies on level ground of floor-5, the brief wants the drawn floor to hold it, and the game map fills these parts light like the islands. Whether people really walk here the walkable data cannot say; that is raised apart, for data. If it turns out that nobody gets here, F007's change is the right one: open it again then."}]
d['new']=[{"role":"data","cell":"I-9","box":[778,848,1490,1270],"ids":["floor-1","floor-2","floor-3","floor-4","floor-5"],"severity":"medium","category":"missing",
 "title":"The walkable data has no floor on the central land",
 "text":"walkable.geojson covers 0 % of floor-1 to floor-5, while the islands have 52 to 95 %. It holds one single square of this land, (1344, 800) to (1376, 832), and its heights (4.95 to 16.05 yalm) are those of the ground there. That looks like floor lost when the data was read, but it is no proof. The five floors are therefore drawn after the heights and the game map. To check in the game's own data or in the game: do people walk on this land, and does home point 1 at (1110, 1183) stand on it, or on the land of nearly the same shape in 30/1? If people walk here, the map is right, and the data should be read again to confirm the edges and the two closed valleys at (1055, 1047) and (1190, 1120). If nobody gets here, the cartographer makes the change F007 describes."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
