import re,json
p='out/decor.svg'; s=open(p).read()
def flight(id,lines):
    return '<path id="%s" class="rm-s-stair" data-layer="stairs" d="%s"/>\n'%(id,' '.join('M%d,%d L%d,%d'%l for l in lines))
V=lambda xs,a,b:[(x,a,x,b) for x in xs]
H=lambda ys,a,b:[(a,y,b,y) for y in ys]
g={
'north-rooms':
 '<circle id="dome" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="864" cy="672" r="7"/>\n'
 '<circle id="dome-top" class="rm-s-decoration" data-layer="landmarks" cx="864" cy="672" r="3"/>\n'
 +flight('stairs-round',H([657,661],860,868))+flight('stairs-platform-north',H([737,741,745],862,866)),
'west-wing': flight('stairs-platform-w1',V([869,873,877],798,802))+flight('stairs-platform-w2',V([915,919,923],798,802)),
'middle-chamber': flight('stairs-west',V(range(966,1017,5),794,806))+flight('stairs-east',V(range(1096,1147,5),794,806))
 +flight('stairs-platform-middle',H([796,800,804],1054,1058))+flight('stairs-south',H([838,843,848],1050,1062)),
'east-wing': flight('stairs-platform-e1',V([1189,1193,1197],798,802))+flight('stairs-platform-e2',V([1235,1239,1243],798,802)),
'entrance': flight('stairs-south-past-exit',H(range(853,889,5),1050,1062)),
}
for k,v in g.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n).*?(</g>)'%k,lambda m:m[1]+v+m[2],s,flags=re.S); assert n==1
open(p,'w').write(s)
d=json.load(open('out/labels.json')); l=d['labels'][0]
l['label'].update(offset=[44,168],align='left',valign='middle',wrap=480)
l['note']='gamemap: printed at (1312, 1018), on one line to the right of the arrow; text from exits.json (rid:z5e2>z389)'
json.dump(d,open('out/labels.json','w'),indent=2)
