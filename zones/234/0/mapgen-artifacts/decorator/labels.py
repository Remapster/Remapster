import json
p='out/labels.json'; d=json.load(open(p))
L=[x for x in d['labels'] if x['type']=='exit']
def lab(i,ty,t,anc,off,al,note,room=None,lead=None,**k):
    e={"id":i,"type":ty,"anchor":{"map":anc},"label":{"text":t,"offset":off,"align":al,"valign":"middle",**k},"note":note}
    if room:e["room"]=room
    if lead is not None:e["leader"]={"points":lead,"shape":"elbow","start":"dot"}
    L.append(e)
def far(i,t,anc,at,bend,room,note,**k):
    lab(i,'building',t,anc,[at[0]-anc[0],at[1]-anc[1]],'left' if at[0]>anc[0] else 'right',note,room,[[bend[0]-anc[0],bend[1]-anc[1]]],**k)
far('shop.inn',"Bat's Lair Inn",[1016,684],[1334,427],[1273,427],271,'gamemap: printed at (1475, 427)')
far('shop.armour',"Deegis's Armour",[1026,794],[1334,540],[1280,540],262,'gamemap: printed at (1510, 540)')
far('shop.knickknacks',"Boytz's Knickknacks",[1028,868],[1334,604],[1292,604],263,'gamemap: printed at (1550, 604)')
far('shop.alchemists',"Alchemists' Guild",[1430,873],[1626,873],[1560,873],260,'gamemap: printed at (1745, 864)',wrap=240)
lab('building.auction','door',"South Auction House",[1088,1015],[-30,112],'center','gamemap: printed at (535, 1212). Moved to the square just south of the building and made two sizes smaller, to keep clear of the walls on both sides: the leader from the printed place crosses four walls',None,[],wrap=200)
L[-1]["leader"].update(shape="straight",attach="top")
far('shop.chocobo',"Chocobo Stables",[1254,1254],[1412,1284],[1284,1284],261,'gamemap: printed at (1592, 1284)')
lab('place.ore',"place","Ore Street",[1400,741],[0,0],'center','gamemap: printed at (1400, 741)')
lab('place.depot',"place","Depot",[807,981],[0,0],'center','gamemap: printed at (807, 981)')
lab('place.southgate',"place","South Gate",[1045,1323.5],[0,0],'center','gamemap: printed at (1042, 1325)')
E={x['id'].split(':')[1]:x for x in L if x['type']=='exit'}
def ex(k,off,gap,length,wrap,**kw):
    e=E[k]; e['label'].update(offset=off,wrap=wrap,**kw); e['arrow'].update(gap=gap,length=length)
ex('z6i0',[0,212],92,84,360)
ex('z6i2',[40,-170.4],66,74,460,valign='middle')
E['z6i4']['anchor']['map']=[460.72,925]
ex('z6i4',[-205.7,-47],56,84,320,align='center')
ex('zmrg',[166,-25],12,130,320)
json.dump({"units":"px","labels":L},open(p,'w'),indent=1)
