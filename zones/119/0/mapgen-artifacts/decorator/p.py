s=open('scratch/build.py').read()
s=s.replace("(594,938),(1425,1010),5.5,2.8","(596,939),(1425,1010),6.4,2.6").replace("(512,722),(560,810),5.8,3","(514,729),(560,810),6,2.6")
a=s.index("used=[];H=[]");b=s.index("print(len(used)")
s=s[:a]+'''used=[]
for lim in (5,1.5):
 for ax,ay in C:
  if lim==1.5 and (ax,ay) not in ((740,1030),(642,1320)): continue
  hw=17 if lim==5 else 15
  best=None
  for dx in range(-26,27,2):
    for dy in range(-10,33,2):
      x,y=ax+dx,ay+28+dy
      if any(abs(x-u)<30 and abs(y-v)<27 for u,v,_ in used): continue
      for n,P in I:
        m=min(dist(q,P) for q in((x-hw,y),(x+hw,y),(x,y-30),(x-9,y-15),(x+9,y-15)))
        if m>=lim:
          sc=dx*dx+dy*dy
          if best is None or sc<best[0]: best=(sc,x,y)
  if best: used.append((*best[1:],lim))
'''+s[b:]
s=s.replace("for i,(x,y) in enumerate(sorted(used","for i,(x,y,lim) in enumerate(sorted(used").replace("[i%5]; w","[i%5] if lim==5 else .9; w")
open('scratch/build.py','w').write(s)
import json
L=json.load(open('out/labels.json'))
for l in L['labels']:
  e=l['id'][-4:]
  def ex(x,y,gap,ln,off,al,va,nt):
    l['anchor']={'map':[x,y]};l['arrow'].update(gap=gap,length=ln);l['label'].update(offset=off,align=al,valign=va);l['note']=nt
  base='exits.json: '
  if e=='z3b2': ex(512,448,14,72,[-32,-64],'right','middle',base+'Sauromugue Champaign; gamemap: printed at (290, 447), left of the arrow; kept in one grid row; anchor at the end of the drawn road')
  if e=='z3b6': ex(1601,480,16,84,[30,-96],'left','middle',base+"The Sanctuary of Zi'Tah; gamemap: printed at (1793, 447), right of the arrow; kept in one grid row; anchor at the end of the drawn road")
  if e=='z3b0': ex(793,1552,14,84,[0,122],'center','top',base+'Tahrongi Canyon; gamemap: printed at (808, 1732), below the arrow; one line, clear of the grid line; anchor at the end of the drawn road')
  if e=='z3b4': ex(1534,1056,12,84,[122,0],'left','middle',base+'Castle Oztroja; the game map prints no name here; anchor at the end of the drawn way')
  if l['id']=='region.galesmouth': l['label']['offset']=[-80,-4.4]; l['note']='gamemap: printed at (1014, 1072); the game map spaces its letters over the canyon; moved 80 px west so that it crosses no ledge'
  if l['id']=='landmark.spine': l['label']['offset']=[104,-18]; l['note']='gamemap: printed at (1698, 1018); a little west and north of it, to leave room for the exit label of Castle Oztroja; no leader, as on the game map'
  if l['id']=='place.outpost': l['label']['offset']=[-219,-77]; l['leader']['points']=[[-77,-77]]; l['note']='gamemap: printed at (378, 625), with this leader; 19 px north, so that the leader passes the ledge'
json.dump(L,open('out/labels.json','w'),indent=1,ensure_ascii=False)
