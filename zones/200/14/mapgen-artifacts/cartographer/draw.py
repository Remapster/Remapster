p='out/drawing.svg'
s=open(p).read()
s=s[:s.index('</defs>')+7]+'''
<g id="passage-west" data-name="Passage West">
<path id="ctx-west" class="rm-f-floor_built" data-layer="context" d="M1280,1049 L1261,1049 L1261,1016 L1240,1016 L1240,1063 L1280,1063 Z"/>
</g>
<g id="corridor" data-name="Corridor">
<path id="floor-corridor" class="rm-f-floor_field" data-layer="floor-L0" d="M1280,1050 L1290,1049 L1299,1050 L1305,1048 L1313,1050 L1322,1049 L1322,1064 L1313,1062 L1304,1060 L1296,1060 L1287,1062 L1280,1062 Z"/>
<path id="wall-corridor-n" class="rm-s-wall" data-layer="walls" d="M1280,1050 L1290,1049 L1299,1050 L1305,1048 L1313,1050 L1322,1049"/>
<path id="wall-corridor-s" class="rm-s-wall" data-layer="walls" d="M1280,1062 L1287,1062 L1296,1060 L1304,1060 L1313,1062 L1322,1064"/>
<path id="wall-arch-n" class="rm-s-wall_built" data-layer="walls" d="M1280,1049 L1280,1052"/>
<path id="wall-arch-s" class="rm-s-wall_built" data-layer="walls" d="M1280,1060 L1280,1063"/>
</g>
<g id="anteroom" data-name="Anteroom">
<path id="floor-anteroom" class="rm-f-floor_built" data-layer="floor-L0" d="M1322,1045 L1348,1045 L1346,1052 L1346,1060 L1348,1067 L1322,1067 Z"/>
<path id="wall-t9115d" class="rm-s-wall_built" data-layer="walls" d="M1322,1051 L1322,1045 L1348,1045"/>
<path id="wall-anteroom-s" class="rm-s-wall_built" data-layer="walls" d="M1322,1061 L1322,1067 L1348,1067"/>
</g>
<g id="chamber" data-name="Chamber">
<path id="floor-chamber" class="rm-f-floor_built" data-layer="floor-L0" d="M1346,1052 A30,30 0 1 1 1346,1060 Z"/>
<path id="wall-t24125" class="rm-s-wall_built" data-layer="walls" d="M1346,1052 A30,30 0 1 1 1346,1060"/>
</g>
</svg>
'''
open(p,'w').write(s)
