import re,sys,html
for f in sys.argv[1:]:
    s=open(f).read(); s=re.sub(r'(?s)<(style|script|svg).*?</\1>','',s); s=re.sub(r'<[^>]+>',' ',s); print('=====',f); print(re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',html.unescape(s))))
