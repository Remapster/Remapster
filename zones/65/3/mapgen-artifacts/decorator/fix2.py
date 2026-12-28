import re,json
p='out/decor.svg'; s=open(p).read()
D={'house-north':'M885,911 L890,906 L902,906 L907,911 L904,915 L899,918 L893,918 L888,915 Z',
'house-south':'M885,1010 L888,1005 L893,1002 L899,1002 L904,1005 L907,1010 L902,1014 L890,1014 Z',
'house-west':'M1071,981 L1075,984 L1077,989 L1077,995 L1075,1000 L1071,1003 L1067,998 L1066,992 L1067,986 Z',
'house-east':'M1141,1137 L1144,1133 L1149,1131 L1155,1131 L1160,1133 L1163,1137 L1158,1141 L1146,1142 Z'}
for k,d in D.items(): s=re.sub(r'(<path id="%s"[^>]* d=")[^"]+'%k,lambda m:m.group(1)+d,s)
open(p,'w').write(s)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='terraces-closed-at-trunks']
h.append({"id":"north-west-terrace-no-way-up","for":["cartographer","reviewer"],"text":"The terrace in the north-west corner of the west court has a ledge along its whole length, and svgq.py reach lists it as an island. The brief names a ramp only at the four houses, none here. I did not find out how people get up there: please check whether the ledge should be open somewhere, or whether nobody gets up.","applies_to":{"box":[758,912,827,986]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; r=open(p).read()
r=re.sub(r'- The trunk bridges.*\n','- How people get up to the terrace in the north-west corner of the west court: its ledge has no opening (see the handoff).\n',r)
open(p,'w').write(r)
