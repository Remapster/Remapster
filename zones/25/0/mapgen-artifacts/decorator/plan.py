tgt={'conifer-127':(857,582),'conifer-156':(1222,1450),'conifer-154':(1281,1440),'conifer-155':(1319,1440),'conifer-153':(1343,1408),'conifer-151':(1349,1348),'conifer-152':(1360,1392),
 'mountain-12':(1420,1215),'mountain-11':(1530,1228),'hill-107':(1470,1178),'hill-106':(1390,1160),'hill-108':(1580,1226)}
moved=[]
def go(ids,reach):
    left=list(ids)
    for i in ids:
        t=tgt.get(i,tuple(items[i][1:3]));sk=set(left)-{i}
        p=move(i,round(t[0]),round(t[1]),reach,sk);left.remove(i)
        o=[round(v) for v in items[i][1:3]]
        if not p:
            k0=items[i][3];items[i][3]=.9;p=move(i,round(t[0]),round(t[1]),reach,sk)
            if not p: items[i][3]=k0
        if p: put(i,*p);moved.append(i);print(i,o,'->',p)
        else: print(i,o,'NO PLACE');gone.append(i)
gone=[]
con=[i for i in items if items[i][0]=='conifer']
bt=[i for i in con if not ok(i,*items[i][1:3],set())]
order=['conifer-156','conifer-154','conifer-155','conifer-151','conifer-153','conifer-152']
go([i for i in bt if i not in order]+order,42)
go(['mountain-12','mountain-11'],26) if 0 else None
def big(i):
    s=sil(i)
    return any(j!=i and o[0]!='conifer' and sil(j).intersection(s).area>(45) for j,o in items.items())
hb=[i for i in items if items[i][0]=='hill' and big(i)]
extra=['hill-106','hill-107','hill-108']
hb=[i for i in hb if i not in extra]
left=set(hb+extra)
for i in('mountain-12','mountain-11'):
    p=move(i,*tgt[i],45,left|{'mountain-11'} if i=='mountain-12' else left);print(i,p);put(i,*p);moved.append(i)
# of a crossing hill pair the second moves only if it still crosses
rest=[]
for i in hb+extra:
    if i in extra or big(i):
        t=tgt.get(i,tuple(items[i][1:3]))
        p=move(i,round(t[0]),round(t[1]),48,set())
        print(i,[round(v) for v in items[i][1:3]],'->',p)
        if p:put(i,*p);moved.append(i)
        else:gone.append(i)
for i in gone:
    T=re.sub(rf'<use id="{i}"[^>]*/>\n?','',T)
for i,y,h in(('lookout.ladder',0,0),):
    T,c=re.subn(r'<path id="lookout\.ladder"[^>]*/>','<path id="lookout.ladder" data-layer="landmarks" class="rm-f-paper rm-s-detail" d="M1530,1476 L1533,1473.5 L1535,1476 L1532,1478.5 Z"/>',T);assert c
print('gone',gone);json.dump(moved,open('scratch/moved.json','w'))
T=re.sub(r'<path id="lookout(\.ladder)?"[^>]*/>\n?','',T)
T=re.sub(r'(<g id="beach"[^>]*>\n)',r'\1<path id="lookout.ladder" data-layer="landmarks" class="rm-f-paper rm-s-detail" d="M1528,1476 L1532,1473 L1534,1475 L1530,1479 Z"/>\n<path id="lookout" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1523,1479 L1528,1475 L1532,1480 L1527,1484 Z"/>\n',T)
