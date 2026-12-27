import re
for m,ids in {'1':['floor-10','wall-10','floor-9'],'14':['floor-2','floor-1'],'15':['floor-11','floor-12','floor-13','wall-93','wall-tfa2c7','wall-17'],'16':['floor-2'],'17':['floor-2']}.items():
    t=open(f'maps/{m}/map.svg').read()
    for i in ids:
        for x in re.finditer(r'<[a-z]+\b[^>]*\bid="[^"]*'+re.escape(i)+r'[^"]*"[^>]*>',t):
            print(m,i,re.sub(r'\s+',' ',x.group(0))[:420])
