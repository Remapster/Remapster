import xml.etree.ElementTree as E,re
r=E.parse('drawing.svg').getroot()
P={}
for e in r.iter():
    if e.get('id') and e.get('d'): P[e.get('id')]=[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in e.get('d').split('M') if s.strip()]
if __name__=='__main__':
    for i in range(30,35):
        for s in P['wall-%d'%i]: print(i,len(s),s[0],s[-1])
    for i in (1,2,3,4,5): print('floor',i,[(len(s),s[0],s[-1]) for s in P['floor-%d'%i]])
    print(re.findall(r'<path id="floor-1"[^>]*>',open('drawing.svg').read())[0][-60:])
