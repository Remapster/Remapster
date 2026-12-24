import re,sys,html
t=open(sys.argv[1]).read()
t=re.sub(r'(?s)<(style|script|svg).*?</\1>','',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t))
print(re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',t)))
