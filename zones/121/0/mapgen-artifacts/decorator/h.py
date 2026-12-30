import sys,re,html
for f in sys.argv[1:]:
    s=open(f).read(); s=re.sub(r'(?s)<(style|script|svg).*?</\1>','',s); s=re.sub(r'<br|</(p|li|h\d|tr|div|td)>','\n<',s)
    print('=====',f); print(re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>','',s))))
