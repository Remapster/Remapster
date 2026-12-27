import re
p='out/drawing.svg';t=open(p).read()
a='A58,58 0 0 1 '
for end,via in {'984,982':'966,1024 971,1000','1066,984':'1024,966 1048,971','1064,1066':'1082,1024 1077,1048','982,1064':'1024,1082 1000,1077'}.items():
    assert t.count(a+end)==2
    t=t.replace(a+end,' '.join(a+q for q in via.split()+[end]))
css=dict(re.findall(r'^\.([\w-]+)(\{.*\})',open('style/tokens.css').read(),re.M))
t=re.sub(r'^\.([\w-]+)\{.*?\}',lambda m:'.'+m[1]+css[m[1]],t,flags=re.M)
open(p,'w').write(t)
