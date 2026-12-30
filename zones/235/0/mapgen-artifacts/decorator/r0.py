import re,json
p='out/decor.svg'; s=open(p).read()
house='M644,992 A88.5,88.5 0 0 1 645,1112 Q650,1128 640,1144 L606,1146 Q584,1143 574,1133 Q565,1124 567,1112 L572,1096 L572,1004 L567,988 Q565,976 574,967 Q584,957 606,954 L640,955 Q650,972 644,992 Z'
lines='M572,1004 L606,1001 L630,997 Q640,996 644,992 M572,1096 L606,1100 L630,1104 Q640,1105 645,1112'
s,a=re.subn(r'(<path id="auction\.house"[^>]* d=")[^"]*',lambda m:m[1]+house,s)
s,b=re.subn(r'(<path id="auction\.lines"[^>]* d=")[^"]*',lambda m:m[1]+lines,s)
s,c=re.subn(r'<path id="auction\.counter"[^>]*/>\n','',s)
assert a==b==c==1; open(p,'w').write(s)
p='out/labels.json'; t=open(p).read(); d=json.loads(t)
l=next(x for x in d['labels'] if x['id']=='shop.auction'); print(l)
l['anchor']['map']=[620,1050]; l['label']['offset']=[-308,-305]; l['leader']['points']=[[-190,-305]]
l['note']=l.get('note','')+'; feedback: auction-house-gold, the dot moved to the middle of the gold, the name and the bend stay'
open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
