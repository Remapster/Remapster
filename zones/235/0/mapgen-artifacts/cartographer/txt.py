import re,sys
t=open(f'style-guide/{sys.argv[1]}.html').read(); print(re.sub(r'\n\s*\n+','\n',re.sub(r'<[^>]+>','',t)))
