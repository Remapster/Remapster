import re
s=open('scratch/build.py').read()
a=s.index('sp={'); b=s.index('doors+=')
m={798:797,990:989,862:861,866:867,926:925,930:931,1058:1059,1118:1117,1122:1123,1182:1181,1186:1187,1246:1245,1250:1251,994:995}
s=s[:a]+re.sub(r'\d+',lambda k:str(m.get(int(k[0]),int(k[0]))),s[a:b])+s[b:]
open('scratch/build.py','w').write(s)
