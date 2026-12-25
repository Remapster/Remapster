import re,sys,html
for p in sys.argv[1:]:
    t=open(f'style-guide/{p}.html').read()
    t=re.sub(r'<(style|script|svg).*?</\1>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t);t=html.unescape(t)
    print('#####',p);print(re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',t)))
