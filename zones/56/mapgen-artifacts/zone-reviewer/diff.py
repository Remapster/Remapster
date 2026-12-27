import re,os,glob
for m in range(1,11):
    for f in('drawing','decor'):
        o=[p for p in glob.glob(f'previous/r0/**/{m}/{f}.svg',recursive=True)]
        import subprocess
        old=open(o[0]).read() if o else subprocess.run(['git','show',f'HEAD~1:maps/{m}/{f}.svg'],capture_output=True,text=True).stdout
        P=lambda s:{re.search(r'\bid="([^"]*)"',t)[1]:re.sub(r'\s+',' ',t) for t in re.findall(r'<(?:path|polygon|polyline|use|g)\b[^>]*>',s) if re.search(r'\bid="',t)}
        a,b=P(old),P(open(f'maps/{m}/{f}.svg').read())
        print(m,f,'| gone',[k for k in a if k not in b],'| new',[k for k in b if k not in a],'| changed',[k for k in a if k in b and a[k]!=b[k]])
