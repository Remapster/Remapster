import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both findings of the last review are fixed: the three small pools show as water with the ways through them open, and the arm to Ro'Maeve is one broad way without inner lines. The ponds, exits, trees and names are as before. One blemish is left: the end of a pale shore line shows about 1 px past its wall."
d['new']=[{"role":"cartographer","cell":"F-8/a1","box":[717,970,721,974],"ids":["wall-11"],"severity":"low","category":"correctness",
"title":"The east end of the shore wall-11 pokes out behind the wall",
"text":"At zoom 12 the pale shore line wall-11 shows about 1 px on the land side of wall-tce387, at about (719.5, 972). W-04 asks that nothing pokes out on the far side. The wall bends there, and compose rounds it to the west of its point at (719, 972). End wall-11 about 1 px further west, at (718, 972), so that its end lies under the wall. wall-12 to wall-14 end cleanly; the ends at tree-15 are hidden."}]
d['changes']=[
{"id":"F016","status":"fixed","why":"pool-1, pool-2 and pool-3 fill the three hollows from wall to wall in the pond colour, with no floor over them and a pale shore on each side, so the ways read as open. That pool-1 is up to 18 px wide follows the nook of the drawn way, and tree-15 covers a good part of pool-3, as expected."},
{"id":"F017","status":"fixed","why":"ledge-1 and ledge-2 are gone, the floor runs out to the outer walls, and the arm reads as one way. ledge-3 is still there."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a,b=r.index('## Routes'),r.index('## Not sure of')
t=r[a:b]
for x,y in [("Open beside tree-2. The two inner lines in the northern arm look like a second pair of walls: raised. The small pool at (714, 975) is not drawn: raised.","Walked again: the northern arm is one broad way now (F017), open beside tree-2, and the pool at (714, 975) shows as water people walk through (F016)."),
("Open; the small pool at (882, 1163) is not drawn: raised.","Walked again: open, and the pool at (882, 1163) shows as water people walk through (F016)."),
("The small pool at (1007, 1355), behind tree-15, is not drawn: raised with the other two.","Walked again: the pool at (1007, 1355) is drawn, and tree-15 covers a good part of it (F016).")]:
    assert x in t; t=t.replace(x,y)
rest=r[b:]
i=rest.index('- The three small pools'); j=rest.index('- The ticket of the last run')
rest=rest[:i]+"""- The three small pools: hollows-with-water names only the four large hollows. The pools are drawn because W-12 asks for them; an editor may still prefer plain floor. That people can wade through comes from the data; nobody has tried it in the game.
- The shelves in the northern arm have no line now, though their tops are up to about 3 yalms high in places, a little over the "about 2 yalms" of W-05. The steps in the brief are 1.8 to 2.3 yalms.
"""+rest[j:]
rest=rest.replace("- crystal-1 is about 7 px high and looks like a speck at normal size.\n","")
k=rest.index('- lint:'); rest=rest[:k]+rest[rest.index('\n',k)+1:]
rest=rest.replace('drops lists 432 spots','drops lists 440 spots')
open('out/report.md','w').write("""# Review r1 of The Sanctuary of Zi'Tah, map 121/0

The 23 cells that changed, or lie next to a change, were looked at. F016 and F017 are fixed. There is one new finding, low: the end of a shore line shows about 1 px past its wall in F-8. The routes near the changes were walked again; the other lines are from r0.

"""+t+rest)
