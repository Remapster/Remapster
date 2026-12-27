import json
p='scratch/build.py';s=open(p).read()
i=s.index('R=[{');j=s.index('WB=P(')
s=s[:i]+'''R=[{"wall-t95f6b":"1022,922 1003,923 999,914 995,911 989,911 986,914 984,922 948,922 934,906 934,893 939,889 982,889 986,893 988,900 990,903 994,903 996,900 999,889 1006,884",
"wall-teeaaa":"1006,884 1015,877 1037,876 1043,881 1044,912 1041,921 1022,922"},
{"wall-t5205d":"947,987 938,987 933,980 930,977 926,977 923,980 920,985 884,985 872,974 870,960 872,946 884,935 909,935 922,947 923,961 926,967 930,967 932,961 934,949 941,941",
"wall-t46d40":"941,941 948,933 985,935 987,944 986,961 991,978 1000,988 1000,998 995,1002 989,995",
"wall-1":"989,995 984,990 978,986 974,988 973,994 976,999 984,1010 987,1030 986,1049 972,1052 949,1050 935,1040 934,1002 939,998 947,998",
"wall-4":"947,998 957,998 962,995 962,989 957,987 947,987"}]
'''+s[j:]
s=s.replace('1163,999 1156,998 1152,992")','1163,999 1156,998 1152,995 1152,989 1156,986 1165,985 1171,979")')
s=s.replace('1178,973 1165,985 1156,986 1152,992")','1178,973 1171,979")')
open(p,'w').write(s)
h=[x for x in json.load(open('out/handoff.json')) if x['id']!='pinches-open']
R=["decorator","reviewer"]
h+=[{"id":"heaps-closed","for":R,"text":"Four tunnels end on each side of a heap of rock, as on the game map: at (928,972), (968,992), (992,907) and (1148,992). The floor between the two ends is left out. This replaces the handoff pinches-open. The surveyor's notes pinches-open and narrow-ways say the data has floor through them; that floor is the ground under the rock.","applies_to":{"box":[916,896,1160,1004]}},
{"id":"heap-open","for":R,"text":"A fifth heap of the same kind stands at (972,1056). It is as high as the others and lies across the tunnel too, but the game map leaves a gap beside it, so the way is drawn open. That gap is the only reason. Nobody has tried it in the game. If it is closed, the mine can still be reached by the way round over G-8 and H-7.","applies_to":{"box":[960,1046,984,1064]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
