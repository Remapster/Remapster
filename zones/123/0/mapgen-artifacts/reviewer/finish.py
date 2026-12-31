import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All four ways into Yhoator Jungle end at a sign that stands alone, and one box top right names the zone, as the ticket asks. The two old arrows are gone, and the woods south of the maze and south of Hidden Valley have trees where the game map draws them. The ways, walls and names read well; nothing is left open."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F006","status":"fixed","why":"the leader stands at x 760 now, about 28 px clear of water.hidden-south, and three trees fill the middle of the wood from about x 682 to 750; the narrow strips that stay bare have no room for a tree"},
{"id":"F008","status":"fixed","why":"two single trees stand between wall-20 and wall-36, about where the game map draws them, clear of both walls and of the dashed ways; the empty outline is gone"},
{"id":"F010","status":"fixed","why":"both arrows and their heads are gone from the finished map; the second and the fourth sign stand alone on the ends of their ways"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
a=s.index('## Routes')
s='''# Review r1 of Yuhtunga Jungle (123/0)

The map has its entrance signs: each of the four ways into Yhoator Jungle ends at a blue sign, and one box top right names the zone. I looked at all 44 cells again, as compose placed the trees anew. No finding is open.

Fixed since r0:

- **F010:** the two old arrows beside the signs are gone.
- **F006:** the wood south of Hidden Valley has trees in its middle, and the leader keeps clear of the pool.
- **F008:** two single trees stand south of the maze, as on the game map.

'''+s[a:]
s=s.replace('Clear; the empty wood stays open as F008.','Clear; the two new trees keep off the ways.')
s=s.replace('The signs are clear; the old arrow at the lower one raised.','The signs are clear, the old arrow is gone.')
open('out/report.md','w').write(s)
