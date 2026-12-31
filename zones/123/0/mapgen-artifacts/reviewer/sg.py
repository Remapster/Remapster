import re,sys
for f in sys.argv[1:]:
    s=open(f'style-guide/{f}.html').read()
    s=re.sub(r'<(style|script|svg).*?</\1>','',s,flags=re.S);s=re.sub(r'<[^>]+>',' ',s);print(re.sub(r'\s*\n\s*','\n',s))
