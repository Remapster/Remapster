import json
p='out/review-delta.json';d=json.load(open(p))
d["coverage"]["L-10"]="bank and water fade out as before";d["coverage"]["M-10"]="bank and water fade out as before"
d["coverage"]["F-8"]="cave to Halvung, arrow and name as before; a twig of the bush of thicket-11 comes too close to Cape Mazklah: raised, low"
d["summary"]="F004 is fixed: the way to the east watchtower is an open way with plain walls. The map still has all that the ticket and the remarks ask for, and every exit can be reached. compose placed the bushes anew; one twig now comes very close to the name Cape Mazklah, a blemish."
d["remarks"]={}
d["new"]=[{"role":"compose","cell":"F-8/d1","box":[776,926,840,972],"ids":["thicket-11","region.cape-mazklah"],"severity":"low","category":"readability","title":"A bush nearly touches the name Cape Mazklah",
"text":"The large pale bush that compose placed for thicket-11 reaches down to about (819,970). Its lowest twig ends less than 2 px from the l of Cape Mazklah at (821,970), in nearly the same tone as the letters. A label keeps 3 px from every line (N-06). The name can still be read. Right: the bush stands a few px higher, or the filling of a wood keeps 3 px from the letters as well."}]
d["changes"]=[{"id":"F004","status":"fixed","why":"floor-4 is natural floor without a seam, wall-1 and wall-2 are plain walls that join wall-6, wall-7 and wall-8, and both ends are open. The course is the same."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def rep(a,b):
  global r
  assert a in r,a
  r=r.replace(a,b)
rep(r[:r.index('## Routes')],"""# Review r1 of 52/1, Bhaflau Thickets (regeneration ticket)

All 43 cells of this review were looked at. F004 is fixed. There is one new finding, a blemish for compose: a bush nearly touches the name Cape Mazklah. The changes the ticket asks for are all still on the map: bushes, tower-aht-urhgan and the nation's banner.

Only the way in I-8 changed in the drawing. The bushes moved because compose placed them anew.

""")
rep("Raised: the way looks like a tunnel in I-8.","Walked again: the way in I-8 now reads as open all along (F004 fixed).")
i=r.index("- **The way in I-8.**");j=r.index("- **The two beaches")
r=r[:i]+"- **The way in I-8.** It is now plain and open, as E-08 asks. The game map shows no join there, so an editor may still want the way to look hidden.\n"+r[j:]
open('out/report.md','w').write(r)
