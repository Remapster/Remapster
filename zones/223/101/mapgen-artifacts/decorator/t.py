import re,html,sys
for f in sys.argv[1:]:
    s=open(f).read()
    s=re.sub(r'<(style|script|svg).*?</\1>','',s,flags=re.S)
    print('=====',f);print(re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>','',s))))
