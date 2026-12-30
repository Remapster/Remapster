import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('towers','tower-stairs','northwest-stairs-end')]
D=['decorator','reviewer']
def box(*b): return {'box':list(b)}
for n,b,x,y,e in(('northwest',(792,503,841,554),816,528,'z37a'),('southwest',(740,1346,766,1404),752,1360,'z37c'),('east',(1183,1004,1240,1044),1216,1024,'z37e')):
    t=f"The {n} Horutoto tower at ({x}, {y}) is drawn as plain field on purpose: no round floor, no ring, no stairs (remark horutoto-towers-no-floor, an exception for this map). It needs its tower stencil there. Exit {e} lies under the tower, so its name belongs to the tower, and no way to it is drawn."
    if n=='southwest': t+=" The closed outline south of it, wall-21, is a rock and stays."
    h.append({'id':f'tower-{n}','for':D,'applies_to':box(*b),'text':t})
h.append({'id':'balga-ledge','for':D,'meant':True,'applies_to':box(824,1194,864,1212),'text':"ledge-101 closes the mouth of the tunnel from Balga's Dais on purpose (remark balga-tunnel-ledge): people drop about 4 yalms from the tunnel to the plain and cannot get back in. It needs the red one-way arrow, pointing east, at about (860, 1201). Exit z37g is therefore reported as not reachable, which is no mistake."})
h.append({'id':'nook-ledge','for':D,'applies_to':box(832,596,860,634),'text':"ledge-102 is the drop at the east side of the raised nook, high side west (remark northwest-nook-ledge). It ends in the open at (842, 627) on purpose: people walk into the nook from the south."})
h.append({'id':'two-rocks','for':D,'applies_to':box(836,996,1330,1332),'text':"wall-90 at (1311, 1008) and wall-91 at (849, 1314) are steep rocks people walk round, with no floor inside (remark two-rocks-outlined). Keep their insides free of floor things."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
