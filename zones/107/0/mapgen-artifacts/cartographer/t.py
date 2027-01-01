import re,sys,html
for f in sys.argv[1:]:
    t=open('style-guide/'+f+'.html').read()
    t=re.sub(r'(?s)<(style|script|svg).*?</\1>','',t); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); print('=====',f); print(re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',t)))
