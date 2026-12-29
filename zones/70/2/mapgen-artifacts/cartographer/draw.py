import pathlib
p=pathlib.Path('out/drawing.svg'); s=p.read_text()
assert '<g ' not in s
g='''<g id="halls" data-name="Halls">
<path id="floor-halls" class="rm-f-floor_built" data-layer="floor-L0" d="M1053,995 L1014,995 L1014,1002 L989,1002 L982,1008 L982,1021 L989,1027 L1014,1027 L1014,1110 L1027,1110 L1027,1133 L1005,1133 L1005,1126 L979,1126 L979,1120 L947,1120 L947,1126 L941,1126 L941,1166 L1005,1166 L1005,1146 L1040,1146 L1040,1110 L1053,1110 L1053,1072 L1072,1072 L1079,1064 L1079,1054 L1072,1046 L1053,1046 Z"/>
<path id="floor-east-door" class="rm-f-floor_built" data-layer="context" d="M1079,1054 L1111,1054 L1111,1064 L1079,1064 Z"/>
<path id="wall-t87c02" class="rm-s-wall_built" data-layer="walls" d="M1079,1054 L1072,1046 L1053,1046 L1053,995 L1014,995 L1014,1002 L989,1002"/>
<path id="wall-t803e4" class="rm-s-wall_built" data-layer="walls" d="M989,1002 L982,1008 L982,1021 L989,1027 L1014,1027 L1014,1110 L1027,1110"/>
<path id="wall-t4d513" class="rm-s-wall_built" data-layer="walls" d="M1027,1110 L1027,1133 L1005,1133"/>
<path id="wall-t8c6e3" class="rm-s-wall_built" data-layer="walls" d="M1005,1133 L1005,1126 L979,1126 L979,1120 L947,1120 L947,1126 L941,1126 L941,1166 L1005,1166 L1005,1146"/>
<path id="wall-t870d9" class="rm-s-wall_built" data-layer="walls" d="M1005,1146 L1040,1146 L1040,1110"/>
<path id="wall-east-side" class="rm-s-wall_built" data-layer="walls" d="M1040,1110 L1053,1110 L1053,1072 L1072,1072 L1079,1064"/>
</g>
'''
p.write_text(s.replace('</svg>',g+'</svg>'))
