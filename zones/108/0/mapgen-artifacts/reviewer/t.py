import sys,re,html
for f in sys.argv[1:]:
  t=open(f+'.html').read()
  t=re.sub(r'(?s)<(style|script|svg).*?</\1>','',t)
  ids=1
  t=re.sub(r'<[^>]+>',' ',t);print('=== '+f+re.sub(r'\s*\n\s*','\n',html.unescape(re.sub(r'[ \t]+',' ',t))))
