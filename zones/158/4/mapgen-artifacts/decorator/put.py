import re,sys,subprocess
s=open('out/decor.svg').read(); s=re.sub(r'\s*<path id="stair-[^>]*/>','',s)
new=subprocess.run([sys.executable,'scratch/stairs.py',sys.argv[1]],capture_output=True,text=True).stdout
i=s.rindex('</g>'); open('out/decor.svg','w').write(s[:i].rstrip()+'\n'+new+s[i:])
