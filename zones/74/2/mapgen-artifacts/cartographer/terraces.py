import json
p='out/drawing.svg'; s=open(p,newline='').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('M908,1091 L957,1091 L957,1212 L949,1212 L949,1237 L959,1247 A87,87 0 0 1 833,1247 L843,1237 L843,1212 L835,1212 L835,1091 L884,1091',
    'M908,1091 L957,1091 L957,1212 L949,1212 M843,1212 L835,1212 L835,1091 L884,1091')
sub('M1091,1140 L1091,1091 L1213,1091 L1213,1212 L1205,1212 L1205,1237 L1215,1247 A87,87 0 0 1 1089,1247 L1099,1237 L1099,1212 L1091,1212 L1091,1164',
    'M1091,1140 L1091,1091 L1213,1091 L1213,1212 L1205,1212 M1099,1212 L1091,1212 L1091,1164')
open(p,'w',newline='').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='terrace-west':
        e.pop('meant',None)
        e['text']="Not floor: nobody gets to this terrace, so it has no floor on purpose and its outline is pale (data-unreached, remark terraces-unreached). It lies 4.5 yalms below the round-ended platform of the hall. The platform's edge stays a dark wall, since people stand at it; the raised kerb on it stops them, and nobody gets up either. The game map leaves that edge out. (Settled on 2026-12-29 by tries in the game client, at the request of Akaden.)"
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open(p,'a').write('\n')
