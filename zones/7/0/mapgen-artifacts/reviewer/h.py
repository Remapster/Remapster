import sys,re,html
for f in sys.argv[1:]:
    t=open(f).read(); t=re.sub(r'(?s)<(style|script|svg).*?</\1>','',t); t=re.sub(r'<[^>]+>',' ',t); print('##',f); print(re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',html.unescape(t))))
