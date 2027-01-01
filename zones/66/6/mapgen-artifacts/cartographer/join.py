import json,re,subprocess
t=next(f for f in json.load(open('findings.json'))['findings'] if f['id']=='F003')['text']
t=t[t.index('The ends to join'):]
svg=open('out/drawing.svg').read()
n=0
for area,name in (('north-hall','north hall'),('south-west-hall','south-west hall'),('east-hall','east hall')):
    part=t[t.index(name+':'):].split(';')[0]
    xml=''
    for a,b,c,d in re.findall(r'\((\d+),(\d+)\) to \((\d+),(\d+)\)',part):
        for p in (f'{a},{b}',f'{c},{d}'):
            ends=[m for m in re.findall(r'data-layer="walls" d="(M[^"]+)"',svg) if m[1:].split()[0]==p or m.split('L')[-1]==p]
            if not ends: print('NO END',p)
        xml+=f'<path id="ledge-auto" class="rm-s-wall" data-layer="walls" d="M{a},{b} L{c},{d}"/>'; n+=1
    r=subprocess.run(['./mgpy','svgq.py','add',area,xml],capture_output=True,text=True); print(r.stdout[-1800:],r.stderr[-600:])
print(n)
