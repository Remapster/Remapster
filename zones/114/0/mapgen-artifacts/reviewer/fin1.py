import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The pond of the Oasis of Garidav now shows, with its edge, and nothing else changed. The cliffs, courts, tunnels and exits are as good as in the last review. Only a blemish is left: the pond's corners are hard."
d['changes']=[{"id":"F001","status":"fixed","why":"Looked at the finished map: both pools and the neck show in the pond's green with their thin edge. The hole in floor-1, the water and the edge have the same points, so no gap shows, and no wall line was added."}]
d['new']=[{"role":"decorator","cell":"F-9/d3","box":[786,1158,824,1212],"ids":["pond.garidav","pond.garidav.edge"],"severity":"low","category":"design",
"title":"The pond's outline has hard corners",
"text":"Close up, the pond of the Oasis of Garidav is a polygon of straight pieces with sharp corners, beside cliffs that bend softly. The style guide shows a pond in the sand with a soft, uneven outline (S-04) and wants the map to look drawn by hand (M-02). Right is the same shape in the same place with rounded bends. The hole in floor-1 has the same points and is the cartographer's: the rounded water has to reach up to or under the floor all round, so that no paper shows between them. At normal size it hardly shows."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('- **Palms.**'); j=r.index('## Checks')
r=r[:i]+"- **Rounding the pond (new, low).** The water and the hole in floor-1 belong to two roles, so rounding one alone could open a gap. It may not be worth another round.\n\n"+r[j:]
r=r.replace("# Review r0 of map 114/0\n\nOne finding: floor-1 hides the pond of the Oasis of Garidav (medium, cartographer).","# Review r1 of map 114/0\n\nF001 is fixed: the pond of the Oasis of Garidav shows. One new finding, low, for the decorator: the pond's outline has hard corners. The palms look right now that the water is there.\n\nThis review looked at the nine cells round the pond. The points and checks below are from r0; the checks give the same results now.")
open('out/report.md','w').write(r)
