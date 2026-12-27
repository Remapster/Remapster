import re
src=open('scratch/build.py').read()
exec(src[src.index('N=['):src.index('F=')])
i=S.index((1113,1097)); j=E.index((1125,1099))
main=N+S[:i+1]+E[j:]; tun=S[i:]+E[:j+1]
s=open('out/drawing.svg').read()
holes=' '.join(d(hole(p),' Z') for p in P)
s=re.sub(r'(<path id="floor-1"[^>]* d=")[^"]*("/>)',lambda m:m[1]+d(main,' Z')+' '+holes+m[2]+'\n<path id="floor-5" class="rm-f-floor_field" data-layer="floor-L0" d="'+d(tun,' Z')+'"/>',s)
open('out/drawing.svg','w').write(s)
