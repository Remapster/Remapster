t=open('scratch/edit.py').read()
a=t.index("    g=max(gs,key=lambda x:x.length)\n"); b=t.index("s=re.sub(r'<path id=\"(ledge-")
t=t[:a]+'''    out=[]
    for i,g in enumerate(gs):
        p=[(round(x),round(y)) for x,y in g.coords]; p=[q for j,q in enumerate(p) if j==0 or q!=p[j-1]]
        out.append(f'<path id="{m[1]}{"" if i==0 else "."+str(i)}"{m[2]}d="{d(p)}"/>')
    return '\\n'.join(out)
'''+t[b:]
t=t.replace('''([^>]*?)d="([^"]*)"',cut,s)''','''([^>]*?)d="([^"]*)"/>',cut,s)''')
open('scratch/edit.py','w').write(t)
