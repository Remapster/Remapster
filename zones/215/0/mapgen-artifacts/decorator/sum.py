import re,sys
for f in sys.argv[1:]:
    print('##',f)
    for l in open(f):
        m=re.match(r'\s*<(g|path|use|circle|polygon|polyline|line)\b',l)
        if not m: continue
        if '#rm-hill' in l: continue
        d=re.search(r' d="([^"]*)"',l)
        s=re.sub(r' d="[^"]*"','',l.strip())
        print(s[:230], '| len',len(d[1]) if d else '', 'sub',d[1].count('M') if d else '')
