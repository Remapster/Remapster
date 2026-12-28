p='out/drawing.svg'; s=open(p).read()
W='class="rm-s-wall_built" data-layer="walls"'
def w(i,d,x=''): return f'<path id="{i}" {W}{x} d="{d}"/>\n'
g='<g id="deck" data-name="Deck">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="M768,531 L1280,531 L1280,890 L1382,890 L1382,1094 L1344,1094 L1344,1402 L1146,1402 L1146,1299 L922,1299 L922,1402 L768,1402 L768,1094 L666,1094 L666,890 L768,890 Z"/>\n'
g+=w('wall-tc77dc','M1280,890 L1280,531 L768,531 L768,890')
g+=w('wall-td7c3c','M1280,890 L1382,890 L1382,1094 L1344,1094')
g+=w('wall-t51373','M768,890 L666,890 L666,1094 L768,1094')
g+=w('wall-te80a3','M768,1094 L768,1402')
g+=w('wall-t21170','M768,1402 L922,1402 L922,1299 L1146,1299')
g+=w('wall-t3e303','M1344,1094 L1344,1402 L1146,1402')
g+=w('ledge-1','M1344,1094 L1114,1094 L1114,1136')
g+=w('ledge-t7cf6a','M922,1299 L922,1172')
g+='</g>\n<g id="cabin" data-name="Cabin">\n'+w('wall-t17b84','M1146,1402 L1146,1120 L1312,1120 L1312,1402',' data-unreached="1"')+'</g>\n'
assert 'id="deck"' not in s
open(p,'w').write(s.replace('</svg>',g+'</svg>'))
