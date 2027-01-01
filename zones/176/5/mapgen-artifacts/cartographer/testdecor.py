import re
s=open('out/drawing.svg').read(); o=open('drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',o).group(1)
st=s[:s.index('</defs>')+7].replace('</style>','.rm-f-pond{fill:#8dae7a;fill-opacity:.6}</style>')
open('out/decor.svg','w').write(st+f'\n<g id="south-cavern" data-name="South cavern">\n<path id="water-1" class="rm-f-pond" data-layer="water" d="{d}"/>\n</g>\n</svg>\n')
