import re,html,sys
for f in sys.argv[1:]:
    t=open(f).read(); t=re.sub(r'(?s)<(style|script).*?</\1>','',t); t=re.sub(r'<(p|li|tr|h\d|div|section|td|figure)[^>]*>','\n',t)
    print('=====',f); print(re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>',' ',t))))
