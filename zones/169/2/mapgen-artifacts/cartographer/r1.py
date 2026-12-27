import re,json
p='out/drawing.svg'; s=open(p).read()
def line(i): return re.search(r'<path id="%s"[^>]*/>'%re.escape(i),s).group(0)
def pts(i): return re.findall(r'-?\d+,-?\d+',re.search(r' d="([^"]*)"',line(i)).group(1))
def area(q):
    q=[tuple(map(int,c.split(','))) for c in q]; return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
for f,pits in (('floor-27',['ledge-t180d3','ledge-t892c8','ledge-42','ledge-43']),('floor-28',['ledge-49','ledge-50','ledge-td8376','ledge-t9421b'])):
    o=line(f); sg=area(pts(f))>0; d=''
    for i in pits:
        q=pts(i); q=q[::-1] if (area(q)>0)==sg else q
        d+=' M'+' L'.join(q)+' Z'
        l=line(i); s=s.replace(l,l.replace(' d="',' data-pit="1" d="'))
    s=s.replace(o,o.replace('Z"','Z'+d+'"'))
for i in ('floor-29','wall-67','wall-68'):
    l=line(i); s=s.replace(l,l.replace('986,742','986,747').replace('998,742','998,747'))
l=line('floor-51'); s=s.replace(l,re.sub(r' d="[^"]*"',' data-covered="no" d="M986,747 L986,726 L998,726 L998,747 Z"',l))
l=line('wall-tf3379.1'); s=s.replace(l,l+'\n<path id="wall-113" data-layer="walls-hidden" class="rm-s-wall_built" d="M1050,1075 L1062,1075"/>')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id'].startswith('pits-'):
        se='south' in e['id']; a,b=('(1003, 1143)','(1015, 1131)') if se else ('(917, 1033)','(905, 1045)')
        e['text']=f'The four sunken floors of this round hall lie 2 to 5 yalms under the walkways and are marked as pits: the walkable data has no floor in them. Not sure: the kerb has two gaps, at {a} and {b}, to the broken corner with the roots, and there the ground goes down less than 1 yalm. If players can walk through, these are no pits.'
    if e['id']=='under-ramp': e['text']=e['text'].replace("Its west end wall","The south wall of the round room is a covered line under the ramp. The corridor's west end wall")
h.append({'id':'kerb-gaps','for':['surveyor','reviewer'],'text':'Please check in the round halls whether the kerb gaps at (917, 1033), (905, 1045), (1003, 1143) and (1015, 1131) can be walked through. The height map shows a short slope there from -21.5 to -22.4, about 2 yalms wide, but the walkable floor ends at the gap; a root lies across it. Gaps as wide in the kerbs of the big halls are walkable.','applies_to':{'box':[904,1030,921,1049]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{'id':'F001','reply':'fixed','text':'The way now goes straight north between x 986 and 998, from the zone line at y 747 to y 726, without the leg to the east. The map floor and its two walls end at y 747. It is marked as not covered, so its sides fade out and are not dashed.','changed':['floor-51','floor-29','wall-67','wall-68']},
{'id':'F002','reply':'fixed','text':'All eight outlines have data-pit="1", and floor-27 and floor-28 have a hole at each. This follows the walkable data, which has no floor at the bottom. One doubt: the kerbs have gaps to the broken corner with the roots, at (917, 1033) and (905, 1045), and in the south-east hall at (1003, 1143) and (1015, 1131). The height map shows a slope of under 1 yalm there, about 2 yalms wide, with a root across it, and gaps as wide are walkable in the big halls. If players can walk through, the sunken floors are no pits but plain floor with a gap in the line. I cannot settle it from the data; see the handoff kerb-gaps.','changed':['ledge-t180d3','ledge-t892c8','ledge-42','ledge-43','floor-27','ledge-49','ledge-50','ledge-td8376','ledge-t9421b','floor-28']},
{'id':'F003','reply':'fixed','text':'Added a covered line from (1050, 1075) to (1062, 1075) on walls-hidden.','changed':['wall-113']}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Toraimarai Canal, 169/2, round r0\n\nNo remarks and no findings to answer.','''# Toraimarai Canal, 169/2, round r1

## This round
- F001: the way past the exit goes straight north to y 726 and fades out there.
- F002: the eight sunken floors of the two round halls are pits, cut out of the floor.
- F003: the south wall of the lower round room is a covered line under the ramp.
- No remarks.''')
r=re.sub(r'- Whether players can climb into the sunken.*','- Whether the sunken floors of the two round halls are pits. The walkable data has no floor there, but the kerb gaps at (917, 1033), (905, 1045), (1003, 1143) and (1015, 1131) look low enough to walk through. In the game, one look settles it.',r)
r=r.replace('the channels, the sunken floors,','the channels, the pits,')
open('out/report.md','w').write(r)
