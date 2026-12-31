import re
s=open('scratch/gen.py').read()
s=s.replace("s=open('decor.svg').read()\n","s=re.sub(r'(<g id=\"[^\"]*\" data-name=\"[^\"]*\">\\n).*?(</g>)',r'\\1\\2',open('decor.svg').read(),flags=re.S)\n")
def sh(m): return ''.join([m[1],re.sub(r'(\d+),(\d+)',lambda k:f'{int(k[1])+5},{int(k[2])-2}',m[2]),m[3]])
s=re.sub(r"(P\('root\.(?:trunk|bark)',[^\"]*\")([^\"]*)(\")",sh,s)
s=s.replace("M1274,1147 Q1285,1142","M1277,1145 Q1285,1141")
open('scratch/gen.py','w').write(s)
