f='scratch/build.py'; s=open(f).read()
a="t=open('drawing.svg').read()"
assert a in s
s=s.replace(a,a+"\nt=t[:t.index('</defs>')+7]+'\\n</svg>\\n'  # canvas and styles only")
s=s.replace("if q not in ends]\n","if q not in ends]\nF=[q for k,q in enumerate(F) if k==0 or q!=F[k-1]]\n")
open(f,'w').write(s)
