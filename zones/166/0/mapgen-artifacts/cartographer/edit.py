import re
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub('data-layer="walls" data-pit="1" d="M566,613','data-layer="walls" d="M566,613')
sub('d="M599,576 L598,590 L596,601 L592,609 L585,617 L602,624 L605,617 L614,598 L616,584 L616,576Z"',
    'd="M600,534 L600,560 L599,576 L598,590 L596,601 L592,609 L585,617 L602,624 L605,617 L614,598 L616,584 L616,576 L617,560 L616,544 L616,534Z"')
sub('d="M599,576 L598,590 L596,601 L592,609 L585,617"/>','d="M600,534 L600,560 L599,576 L598,590 L596,601 L592,609 L585,617"/>')
sub('d="M602,624 L605,617 L614,598 L616,584 L616,576"/>\n</g>','''d="M602,624 L605,617 L614,598 L616,584 L616,576 L617,560 L616,544 L616,534"/>
</g>
<g id="round-chamber" data-name="Round Chamber">
<path id="floor-9" class="rm-f-floor_built" data-layer="floor-L0" d="M603,534 L598,534 L598,513 L603,513 L603,508 A28,28 0 1 1 613,508 L613,513 L618,513 L618,534Z"/>
<path id="wall-5" class="rm-s-wall_built" data-layer="walls" d="M603,534 L598,534 L598,513 L603,513 L603,508 A28,28 0 1 1 613,508 L613,513 L618,513 L618,534 L613,534"/>
</g>''')
s,n=re.subn(r'<path id="floor-7"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
