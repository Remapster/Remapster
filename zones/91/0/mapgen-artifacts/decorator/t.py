import re,sys
for f in sys.argv[1:]:
    t=open(f,encoding='utf8').read()
    t=re.sub(r'<(style|svg|script)\b.*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'[ \t]+',' ',t); print(re.sub(r'\s*\n\s*','\n',t))
