import re
s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
s=re.sub(r"north=.*","north=['1150,728','1172,690','1130,650','1020,636','910,650','876,690','900,728']",s)
s=re.sub(r"west=.*","west=['640,1238','590,1252','550,1224','544,1170','570,1126','625,1116']",s)
s=re.sub(r"south=.*","south=P('wall-59')[::-1]+P('wall-60')",s)
r("1000,1120,1.1","991,1118,1.1");r("1090,1124,.95","1101,1120,.9");r("1060,1142,1.1","1078,1156,1.05");r("984,1216,.9","980,1221,.9")
r("(1138,1152,.95,0)","(1128,1180,.95,0)")
s=re.sub(r"add\('jetty','<rect.*\n","",s)
r("b=open('decor.svg').read()\n","b=open('decor.svg').read()\nb=re.sub(r'<g id=\"south-islet\".*?</g>\\n','',b,flags=re.S)\nb=re.sub(r'(<g id=\"[^\"]*\" data-name[^>]*>\\n).*?(</g>)',r'\\1\\2',b,flags=re.S)\n")
open('scratch/build.py','w').write(s)
