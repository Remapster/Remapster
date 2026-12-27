import re,json
p='out/drawing.svg';s=open(p).read()
l=re.search(r'<path id="wall-110".*?/>',s).group(0)
pts=re.search(r' d="M([^"]*)"',l).group(1).split(' L')
a=pts.index('1011,1404');b=pts.index('1037,1404');assert a<b and not re.search(r'wall-11[45]"',s)
mk=lambda i,q,x='':f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{x} d="M{" L".join(q)}"/>'
s=s.replace(l,'\n'.join([mk('wall-110',pts[:a+1]),mk('wall-114',pts[a:b+1],' data-unreached="1"'),mk('wall-115',pts[b:])]))
s=s.replace('<path id="floor-15" ','<path id="floor-15" data-unreached="1" ')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='lower-south-hall': e['text']="The hall below the balcony, with a round chamber on each side, is not on the game map. It lies 6 yalm under the balcony at (1024,1412) and no walkway leads to it. It is drawn as a place nobody reaches (F001): floor-15 and wall-114 carry data-unreached, so its lines are paler on purpose. The balcony's edge, wall-113, keeps full lines, as people stand there. I found no proof that players can drop down, so no arrow."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"I have no proof that players can drop from the balcony, so the hall steps back. wall-110 is split at (1011,1404) and (1037,1404): the hall's own part is now wall-114 with data-unreached, and floor-15 has the mark too. The rest, wall-110 to the west and the new wall-115 to the east, and the balcony's edge wall-113 keep full lines. No shape was changed.","changed":["floor-15","wall-110","wall-114","wall-115"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("First round: no remarks and no findings to answer.\n","First round: no remarks and no findings to answer.\n\n## Round r1\n- F001, fixed: the hall below the south balcony is marked as not reached, so its lines are paler. wall-110 is split for it; no shape was changed. The only change in the brief is the handoff notes it now repeats, which ask for nothing in the drawing.\n",1)
r=r.replace("- Whether players can drop from the balcony to the hall below.","- Whether players can drop from the balcony to the hall below. I found no proof of it. If they can, the mark from F001 has to come off and a red arrow is needed.")
open('out/report.md','w').write(r)
