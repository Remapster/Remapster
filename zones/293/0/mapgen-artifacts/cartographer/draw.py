p='out/drawing.svg'
s=open(p).read()
b='''<g id="hall" data-name="Hall">
<path id="floor-hall" class="rm-f-floor_built" data-layer="floor-L0" d="M894,477 L913,491 L942,501 L1030,506 L1063,498 L1106,478 L1106,1077 L1038,1077 L1038,1038 L1019,1038 L1019,1115 L1029,1115 L1029,1350 L1182,1350 L1182,1600 L1125,1600 L1125,1408 L971,1408 L971,1115 L981,1115 L981,1038 L962,1038 L962,1077 L894,1077 Z"/>
<path id="wall-t440fa" class="rm-s-wall" data-layer="walls" d="M894,477 L913,491 L942,501 L1030,506 L1063,498 L1106,478"/>
<path id="wall-t83bc6" class="rm-s-wall_built" data-layer="walls" d="M894,477 L894,1077 L962,1077 L962,1038 L981,1038 L981,1077"/>
<path id="wall-t57148" class="rm-s-wall_built" data-layer="walls" d="M1106,478 L1106,1077 L1038,1077 L1038,1038 L1019,1038 L1019,1077"/>
<path id="wall-block-west" class="rm-s-wall_built" data-layer="walls" d="M962,1077 L981,1077"/>
<path id="wall-block-east" class="rm-s-wall_built" data-layer="walls" d="M1019,1077 L1038,1077"/>
</g>
<g id="corridor" data-name="Corridor">
<path id="wall-t39b98" class="rm-s-wall_built" data-layer="walls" d="M981,1077 L981,1115 L971,1115 L971,1408 L1125,1408 L1125,1600"/>
<path id="wall-ta687e" class="rm-s-wall_built" data-layer="walls" d="M1019,1077 L1019,1115 L1029,1115 L1029,1350 L1182,1350 L1182,1600"/>
<path id="wall-t3c560" class="rm-s-wall_built" data-layer="walls" d="M1125,1600 L1182,1600"/>
</g>
'''
assert 'id="hall"' not in s
open(p,'w').write(s.replace('</svg>',b+'</svg>'))
