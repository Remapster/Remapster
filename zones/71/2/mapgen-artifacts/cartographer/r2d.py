s=open('scratch/build.py').read()
i=s.index("            i=out[-1]; out[-1]="); j=s.index("\n",i)
s=s[:i]+"i=out[-1]; out[-1]=i[:i.index(' d=')]+f' d=\"{path(T(m([(x,808),(x,819)])),0)}\"/>'; pier(T(m([(b,804),(x,804),(x,800)])))".rjust(0).replace("i=out","            i=out",1)+s[j:]
open('scratch/build.py','w').write(s)
