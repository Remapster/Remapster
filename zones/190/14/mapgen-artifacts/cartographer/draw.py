import re
p='out/drawing.svg'
s=open(p).read()
W='class="rm-s-wall_built" data-layer="walls"'
N='class="rm-s-wall" data-layer="walls"'
# circle centre 608,864 r 28: at x 604/612 y = 892
L="601,919 601,930 603,936 603,941 601,946 602,951 599,957 599,960"
R="615,919 615,930 616,937 616,944 615,951 617,957 617,960"
rR=" ".join(R.split()[::-1])
body=f'''<g id="tomb-chamber" data-name="Round chamber">
<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="M603,892 A28,28 0 1 1 613,892 L613,896 L618,896 L618,918 L598,918 L598,896 L603,896 Z"/>
<path id="wall-t82920" {W} d="M603,918 L598,918 L598,896 L603,896 L603,892 A28,28 0 1 1 613,892 L613,896 L618,896 L618,918 L613,918"/>
</g>
<g id="tomb-corridor" data-name="Corridor to 190/2">
<polygon id="floor-2" class="rm-f-floor_field" data-layer="floor-L0" points="601,918 {L} {rR} 615,918"/>
<polyline id="wall-t34784" {N} points="{L}"/>
<polyline id="wall-tb07b4" {N} points="{R}"/>
<polygon id="floor-3" class="rm-f-floor_field" data-layer="context" points="CTX"/>
</g>
'''
ctx="599,960 600,964 600,976 592,984 587,995 590,1009 586,1016 588,1036 586,1060 627,1060 625,1036 626,1014 630,1011 648,1011 667,999 680,1000 700,1002 700,988 680,987 670,980 659,976 648,972 634,974 624,971 616,976 614,970 617,960"
body=body.replace("CTX",ctx)
s=re.sub(r'<g id="tomb.*(?=</svg>)','',s,flags=re.S).replace('</svg>',body+'</svg>')
open(p,'w').write(s)
