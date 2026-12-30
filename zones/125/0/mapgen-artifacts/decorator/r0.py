import json,re
P='out/labels.json'; d=json.load(open(P)); L={l['id'].split(':')[-1]:l for l in d['labels']}
SRC=lambda l:l['note'].split(' | ')[0]
ONLY='people only arrive here (E-09, ruin-drop-arrows), so a leader in place of the brown arrow'
def name(k,at,align,why=None,anchor=None):
    l=L[k]
    if anchor: l['anchor']['map']=list(anchor)
    a=l['anchor']['map']; l['label'].update(offset=[round(at[0]-a[0],1),round(at[1]-a[1],1)],align=align,valign='middle')
    if why is not None: l['note']=SRC(l)+' | '+why
    return l
def lead(k,anchor,at,align,pts,attach,why):
    l=name(k,at,align,why,anchor); l.pop('arrow',None)
    l['leader']={'points':[[x-anchor[0],y-anchor[1]] for x,y in pts],'shape':'straight','start':'dot','attach':attach}
def arrow(k,start,ang,length,at,align,why):
    l=name(k,at,align,why,start); l.pop('leader',None); l['arrow']={'angle':ang,'gap':0,'length':length}
ROOM='no room for the name on the sand, so it stands on the paper outside the cliffs with a leader; '
NUM='moved so that its second line stands clear (#92)'
lead('z3hm',(1072,731),(1036,525),'right',[(1000,690)],'bottom',ROOM+NUM+'; wrapped to stand beside the name of z3he')
L['z3hm']['label']['wrap']=220
lead('z3he',(898,688),(800,534),'right',[(790,567)],'bottom',ROOM+NUM)
lead('z3hs',(849,762),(740,540),'left',[],'bottom','the name is that of z3he')
lead('z3hu',(744,881),(565,897),'right',[(730,905)],'right',NUM)
lead('z3hi',(848,1056),(750,1046),'right',[],'right',ONLY+'; '+NUM)
lead('z3hk',(1331,938),(1424,1043),'right',[(1345,955)],'top',ONLY+'; '+NUM)
lead('z3hg',(1026,1168),(1064,1239),'left',[],'top',ONLY+'; '+NUM)
lead('z3ho',(430.5,1345),(350,1293),'right',[],'right',ONLY+'; '+NUM)
lead('z3hq',(403,1211),(354,1245),'left',[],'right',ONLY+'; the name is that of z3ho')
arrow('z3h0',(1441,984),90,122,(1560,1145),'center','moved down and right, clear of the number of z3hk (#92)')
arrow('z3ha',(1292,1168),28,82,(1408,1238),'left',NUM)
arrow('z3hc',(504,1582),180,45,(436,1555),'right',NUM)
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False)
D='out/decor.svg'; s=open(D).read()
A=[('ruin-west','west-e',792,783,180),('ruin-west','west-s',720,824,270),('ruin-central','central-e',1272,912,180),('ruin-south','south-e',984,1200,180),('ruin-south','south-n',880,1128,90),('ruin-scorchvale','scorchvale-n',456,1264,0),('ruin-scorchvale','scorchvale-s',488,1360,0)]
K=.3
s=re.sub(r'<use id="one-way\.(west|central|south|scorchvale)-[^\n]*\n','',s)
for g,i,x,y,r in A:
    t=f' transform="rotate({r} {x} {y})"' if r else ''
    u=f'<use id="one-way.{i}" data-layer="decorations" href="#rm-one-way" x="{x-44*K:.1f}" y="{y-21*K:.1f}" width="{112*K:.1f}" height="{40*K:.0f}"{t}/>\n'
    m=re.search(rf'<g id="{g}"[^>]*>\n',s); e=s.index('</g>',m.end()); s=s[:e]+u+s[e:]
open(D,'w').write(s)
