import re,json
p='out/drawing.svg'; s=open(p).read()
R={r['id']:r['text'] for r in json.load(open('cartographer.feedback.json'))['remarks']}
def pts(rid):
    t=R[rid].split('. It has no gap')[0]
    return 'M'+' L'.join(f'{a},{b}' for a,b in re.findall(r'\((\d+),(\d+)\)',t))
def line(i): 
    m=re.findall(rf'<path id="{re.escape(i)}"[^\n]*\n',s); assert len(m)==1,(i,len(m)); return m[0]
def setd(i,d):
    global s; o=line(i); s=s.replace(o,re.sub(r' d="[^"]*"',f' d="{d}"',o))
def rm(i):
    global s; s=s.replace(line(i),'')
for rid,keep,gone in [('bank-j7-whole','wall-6',['wall-7','wall-8']),
  ('bank-j8-whole','ledge-t0541c',['wall-9','ledge-td6f0b','ledge-t2136c']),
  ('bank-h8-whole','ledge-tf4a77',['wall-12']),
  ('bank-e9-whole','ledge-t7b5a6',['ledge-t83849']),
  ('bank-f6-whole','wall-10',['wall-11'])]:
    setd(keep,pts(rid)); print(keep,pts(rid))
    for g in gone: rm(g)
o=line('wall-t75e73'); d=re.search(r' d="([^"]*)"',o)[1]
a,b=d.split(' L901,1110 '); at='class="rm-s-wall" data-layer="walls"'; un=at+' data-unreached="1"'
new=(f'<path id="wall-t75e73" {at} d="{a} L901,1110"/>\n<path id="wall-t75e73.1" {un} d="M901,1110 {b}"/>\n'
 f'<path id="wall-64" {at} d="M901,1110 L905,1117 L913,1121 L915,1121"/>\n<path id="wall-65" {at} d="M917,1128 L918,1134 L924,1136"/>\n')
assert 'id="wall-64"' not in s and 'id="wall-65"' not in s
s=s.replace(o,new)
for i in('wall-t0a180','wall-t47443'):
    o=line(i); s=s.replace(o,o.replace(at,un))
open(p,'w').write(s)
