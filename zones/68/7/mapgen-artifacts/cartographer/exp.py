import re,sys
s=open('scratch/good.svg').read();m=sys.argv[1]
if m=='groups':
    for k in range(6,11):
        x=re.search(r'<path id="floor-%d" .*?/>\n'%k,s)[0]
        s=s.replace(x,'').replace('</svg>','<g id="area-%d" data-name="Area %d">\n%s</g>\n</svg>'%(k,k,x))
if m in('walls','gap'):
    C=[((1003,1004),(992,1014)),((987,1027),(976,1034)),((937,1146),(933,1158)),((694,1339),(702,1351)),((660,1356),(650,1370))]
    w=''.join('<path id="wall-%d" class="rm-s-wall" data-layer="walls" d="M%d,%d L%d,%d"/>\n'%(90+i,*a,*b) for i,(a,b) in enumerate(C))
    s=s.replace('</g>\n</svg>',w+'</g>\n</svg>')
if m=='apart': # only the exit tunnel and steep tunnel left out
    for k in (9,): s=re.sub(r'<path id="floor-%d" .*?/>\n'%k,'',s)
open('out/drawing.svg','w').write(s)
