s=open('scratch/build.py').read()
s=s.replace('1070,1380','1072,1380').replace('1070,1351','1072,1351').replace('1060,1376 1063,1368 1067,1370 1068,1385 1064,1390 1060,1386','1058,1376 1061,1368 1065,1370 1066,1385 1062,1390 1058,1386')
s=s.replace('+("" if seen[t]==1 else f"-{seen[t]}")','+("" if tot[t]==1 else f".{seen[t]}")').replace('seen={};k=0','seen={};k=0\nfrom collections import Counter\ntot=Counter(w[1] for w in W+HID)')
open('scratch/build.py','w').write(s)
