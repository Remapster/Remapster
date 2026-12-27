import json,sys
v=sys.argv[1]
p='out/labels.json';D=json.load(open(p))
S={ # id: anchor, angle, length, centre(or edge) of text, align, wrap-text, why
'z7i0':((604,330),270,64,(604,216),'center','Woh Gates','arrow from the end of the drawn road'),
'z7i2':((1812,512),0,84,(1868,548),'center','Moh Gates','under its arrow: no room between the road and the frame'),
'z7i4':((548,1791),180,76,(452,1791),'right','Dho Gates','arrow from the end of the drawn road, which turns west'),
'z7i6':((1686,1791),0,76,(1782,1791),'left','Sih Gates','arrow from the end of the drawn road, which turns east'),
}
S['z7i8']=((1243,944),90,28,(1246,996),'center','Yorcia Weald','') if v=='A' else ((1243,940),90,8,(1296,1000),'center','Yorcia\nWeald','')
for l in D['labels']:
    k=l['id'].split(':')[1]; a,ang,ln,t,al,tx,why=S[k]
    l['anchor']['map']=list(a); l['arrow']={'angle':ang,'gap':4,'length':ln}
    l['label'].update(align=al,valign='middle',text=tx,offset=[t[0]-a[0],t[1]-a[1]])
    l['note']=l['note'].split(' | ')[0]+(' | '+why if why else '')
json.dump(D,open(p,'w'),indent=1,ensure_ascii=False)
