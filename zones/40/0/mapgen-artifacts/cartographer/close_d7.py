import re,json
p='out/drawing.svg'; s=open(p).read()
def sub(i,f):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%i,s); assert m,i
    s=s[:m.start(2)]+f(m.group(2))+s[m.end(2):]
def fl(d):
    a,rest=d.split(' Z',1)
    st='M523,842 L526,839 L538,842 L541,844 L551,847 L554,854 L563,859 '
    k=a.index('L566,846 L557,834'); assert a.startswith(st)
    return 'M559,853 L561,857 L563,859 '+a[len(st):k]+'L567,847 Z'+rest
sub('floor-1',fl)
sub('wall-tccfd0',lambda d:'M559,853 L561,857 L563,859')
sub('wall-td1b43',lambda d:d[:d.index('L566,846')]+'L567,847 L559,853')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='d7-way-closed':
        e['applies_to']['box']=[444,808,572,874]
        e['text']="Place 4, remark gone-exit-d7, finding F002: three new rocks stand across the way from rock wall to rock wall, and the walkable floor ends in front of them. The way is closed there, at about (559,853), by a natural wall. Everything west of it, to x 447, is gone from the drawing: floor and walls, with nothing paler in their place. Nothing else belongs there either: no decoration, name or arrow. The game map still draws the way to about x 460; the difference is meant. No exit label."
    if e['id']=='f6-tunnel-closed':
        e['text']+=" The new rocks of place 3 do not close it, unlike those at D-7: the walkable floor goes on past their west side, through an opening of about 2.5 to 3 yalms, up to the mouth. The brief lists the tunnel's floor as floor no path reaches, but the view into the mouth from (765,730) shows open ground with no step or rock."
    if e['id']=='all-ways-closed': e['applies_to']['box']=[556,653,1526,1230]
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F002","reply":"fixed","text":"The three rocks close the way, as you say: in 3D they stand from wall to wall and the walkable floor ends at x 560. A natural wall now closes it there: wall-tccfd0 runs from (563,859) by (561,857) to (559,853), and wall-td1b43 meets it there from (567,847). West of it floor-1 and both walls are gone, with nothing in their place.","changed":["floor-1","wall-tccfd0","wall-td1b43"]}],open('out/replies.json','w'),indent=2)
