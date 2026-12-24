import json,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
L=json.loads((R/'labels.json').read_text()) if len((R/'labels.json').read_text())>100 else json.loads((R/'scratch/labels0.json').read_text())
B=[]
def b(i,room,a,txt,xy,note,pts=None,al='left',wrap=None):
    e={"id":i,"type":"building","anchor":{"map":list(a)},"label":{"text":txt,"offset":[xy[0]-a[0],xy[1]-a[1]],"align":al,"valign":"middle"},"note":note}
    if room: e["room"]=room
    if wrap: e["label"]["wrap"]=wrap
    if pts is not None: e["leader"]={"points":[[x-a[0],y-a[1]] for x,y in pts],"shape":"straight" if not pts else "elbow","start":"dot"}
    B.append(e)
b("hero",403,(915,385),"House of the Hero",(652,352),"gamemap: printed at (459, 352)",[(876,352)],"right")
b("yoran-oran",402,(666,604),"Yoran-Oran's Manor",(214,512),"gamemap: printed at (349, 518), on two lines",[(574,512)],wrap=290)
b("koru-moru",401,(625,891),"Koru-Moru's Manor",(268,1150),"gamemap: printed at (398, 1162), on two lines",[(625,1150)],wrap=280)
b("zonpa-zippa",404,(1390,605),"Zonpa-Zippa's Manor",(1569,500),"gamemap: printed at (1719, 498), on two lines",[(1495,500)],wrap=310)
b("consulate-of-jeuno",406,(1427,780),"Consulate of Jeuno",(1646,656),"gamemap: printed at (1751, 696), on two lines; moved up between two grid lines",[(1551,656)],wrap=170)
b("shantotto",405,(1443,927),"Shantotto's Manor",(1652,1032),"gamemap: printed at (1765, 1042), on two lines",[(1548,1032)],wrap=240)
b("north-auction-house",None,(1232,1448),"North Auction House",(1456,1408),"gamemap: printed at (1614, 1407), on two lines",[(1272,1408)],wrap=330)
b("heavens-tower",None,(1024,768),"Heavens Tower",(1024,768),"gamemap: printed at (1027, 763), on two lines",None,"center",wrap=185)
X={"z6n6":((966,476),(692,416),"right",3,20,135),"z6n0":((268,822),(168,898),"left",12,84,180),
 "z6n2":((1334,1866),(1084,1918),"left",14,84,90),"zmr8":((192,1664),(98,1535),"left",14,60,180)}
for e in L["labels"]:
    k=e["id"].split(":")[1]
    a,xy,al,g,n,ang=X[k]
    e["anchor"]["map"]=list(a); e["arrow"]={"angle":ang,"gap":g,"length":n}
    e["label"].update(align=al,offset=[xy[0]-a[0],xy[1]-a[1]],valign="middle")
    if k!="z6n6": e["label"]["wrap"]=240
    else: e["label"]["wrap"]=400; e["leader"]={"points":[[800-a[0],416-a[1]]],"shape":"elbow","start":"none"}
L["labels"]+=B
(R/'out/labels.json').write_text(json.dumps(L,indent=1,ensure_ascii=False))
