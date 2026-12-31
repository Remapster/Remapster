import sys,re,html
for f in sys.argv[1:]:
    t=open(f).read();t=re.sub(r'(?s)<(style|script|svg).*?</\1>','',t);t=re.sub(r'<[^>]+>','',t);print(re.sub(r'\n\s*\n+','\n',html.unescape(t)))
