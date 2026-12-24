import json,subprocess
d=json.loads(subprocess.check_output(['git','show','HEAD:./out/labels.json']))
ex={l['id'].split(':')[-1]:l for l in d['labels'] if l['type']=='exit'}
def L(id,type,anchor,text,at,align,bend,note,**k):
    lab={"text":text,"offset":[at[0]-anchor[0],at[1]-anchor[1]],"align":align,"valign":"middle"}
    lab.update(k.pop('lab',{}))
    e={"id":id,"type":type,"anchor":{"map":list(anchor)},"label":lab}
    if bend: e["leader"]={"points":[[bend[0]-anchor[0],bend[1]-anchor[1]]],"shape":"elbow","start":"dot"}
    e.update(k); e["note"]=note; return e
G="gamemap: printed at (%d, %d)"
ls=[
L("place.holy-owens-square","place",(1100,793),"Holy Owen's Square",(926,661),"right",(997,661),G%(720,661)),
L("shop.chamber","building",(1040,868),"Chamber of\nCommerce and Industry",(870,772),"right",(966,794),G%(610,780)),
L("shop.auction-house","building",(1097,930),"Lower Auction House",(860,930),"right",(1000,930),G%(620,921)),
L("place.market-bridge","place",(935,1150),"Market Bridge",(880,1150),"right",None,G%(792,1141)+"; moved west, off the street's wall"),
L("shop.neptunes-spire","building",(1250,846),"Neptune's\nSpire Inn",(1416,872),"left",(1310,872),G%(1520,947),room=455),
L("place.tenshodo","region",(1285,985),"Tenshodo HQ",(1340,1010),"left",None,"brief: tenshodo-hall",room=456),
L("place.aldos-room","region",(1216,1015),"Aldo's Room",(1300,1050),"left",(1250,1050),"brief: aldos-room",room=457),
L("shop.merry-minstrel","building",(1104,1034),"Merry Minstrel\nMeadhouse",(1289,1130),"left",(1200,1130),G%(1430,1112),room=462),
L("shop.othons-garments","building",(1074,1122),"Othon's Garments",(1289,1256),"left",(1208,1256),G%(1425,1241),room=458),
L("shop.waag-deeg","building",(1050,1114),"Waag-Deeg's Magic Shop",(1307,1310),"left",(1150,1310),G%(1550,1314),room=461),
L("shop.gems","building",(1029,1206),"Gems by Kshama",(1289,1430),"left",(1253,1430),G%(1425,1430),room=459),
L("shop.chocobo-stables","building",(884,1449),"Chocobo Stables",(1049,1577),"left",(1012,1577),G%(1225,1614),room=454),
]
def E(i,a,ang,gap,L,at,al):
    e=ex[i]; e["anchor"]={"map":list(a)}; e["arrow"]={"angle":ang,"gap":gap,"length":L}
    e["label"].update(offset=[round(at[0]-a[0],1),round(at[1]-a[1],1)],align=al,valign="middle")
E("z6t0",(758.2,1474.2),120,108,80,(640,1664),"right")
E("z6t2",(1100,592),225,74,66,(955,501),"right")
E("z6t4",(1354,738),15,45,70,(1486,772),"left")
E("zmru",(1292.6,548.6),300,20,80,(1342,384),"left")
json.dump({"units":"px","labels":list(ex.values())+ls},open('out/labels.json','w'),indent=1)
