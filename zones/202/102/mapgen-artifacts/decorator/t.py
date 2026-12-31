import re,sys,html
for f in sys.argv[1:]:
    print('==',f)
    t=open(f).read()
    t=re.sub(r'(?s)<(style|script|svg).*?</\1>','',t)
    t=re.sub(r'<[^>]+>','',t)
    print(re.sub(r'\n\s*\n+','\n',html.unescape(t)))
