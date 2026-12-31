import re
P='out/drawing.svg'; s=open(P).read()
a=s.index('<g id="crystal-ridges"'); b=s.index('</g>\n',a)+5
ps=re.findall(r'<path id="chain-wall-\d".*?/>',s[a:b]); assert len(ps)==3
s=s[:a]+''.join('<g id="chain-wall-%d" data-name="Crystal ridge %d">\n%s\n</g>\n'%(i+1,i+1,p.replace('chain-wall-%d'%(i+1),'wall-%d'%(300+i))) for i,p in enumerate(ps))+s[b:]
i=s.index('id="ledge-338"'); j=s.index('/>',i); assert 'L1058,975' in s[i:j]
s=s[:i]+s[i:j].replace('L1058,975','L1052,975')+s[j:]
open(P,'w').write(s)
