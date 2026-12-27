import re,sys
for m in sys.argv[1:]:
    for f in ('drawing','decor'):
        t=open(f'maps/{m}/{f}.svg').read()
        print('=====',m,f)
        g=''
        for tag in re.findall(r'<(?:g|path|rect|polygon|line|use|polyline|circle|ellipse)\b[^>]*>',t):
            print(re.sub(r'\s+',' ',tag)[:330])
