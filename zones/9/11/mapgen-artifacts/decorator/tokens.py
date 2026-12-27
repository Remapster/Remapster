import re
p='out/decor.svg'; s=open(p,encoding='utf-8').read(); t=open('style/tokens.css',encoding='utf-8').read().strip()
s,n=re.subn(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+t+'\n'+m[2],s,flags=re.S)
assert n==1; open(p,'w',encoding='utf-8').write(s)
