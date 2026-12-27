p='out/drawing.svg'
s=open(p).read()
W='class="rm-s-wall_built" data-layer="walls"'
F='class="rm-f-floor_built" data-layer="floor-L0"'
ARC='A87,87 0 0 1 1087,929'
body=f'''
<g id="lower-hall" data-name="Lower hall">
<path id="floor-1" {F} fill-rule="evenodd" d="M961,929 {ARC} L1077,939 L1077,964 L1043,964 L1043,953 A19,19 0 0 0 1005,953 L1005,964 L971,964 L971,939 Z M993,952 L993,955 L996,957 L999,955 L999,952 L996,950 Z M1052,950 L1049,952 L1049,955 L1052,957 L1055,955 L1055,952 Z"/>
<path id="wall-1" {W} d="M961,929 {ARC}"/>
<path id="wall-tc6f88" {W} d="M971,964 L971,939 L961,929"/>
<path id="wall-t3059b" {W} d="M1077,964 L1077,939 L1087,929"/>
<path id="wall-t2c83a" {W} d="M993,952 L993,955 L996,957 L999,955 L999,952 L996,950 Z"/>
<path id="wall-t5e39c" {W} d="M1052,950 L1049,952 L1049,955 L1052,957 L1055,955 L1055,952 Z"/>
</g>
<g id="hall" data-name="Hall">
<path id="floor-2" {F} d="M963,964 L1005,964 L1005,953 A19,19 0 0 1 1043,953 L1043,964 L1085,964 L1085,1021 L963,1021 Z"/>
<path id="ledge-t87428" {W} d="M971,964 L1005,964 L1005,953 A19,19 0 0 1 1043,953 L1043,964 L1077,964"/>
<path id="wall-t87428" {W} d="M971,964 L963,964 L963,1021 L1012,1021 L1012,1056"/>
<path id="wall-t66188" {W} d="M1077,964 L1085,964 L1085,1021 L1036,1021 L1036,1056"/>
</g>
<g id="corridor" data-name="Corridor">
<path id="floor-3" {F} d="M1012,1021 L1036,1021 L1036,1164 L972,1164 L972,1184 L948,1184 L948,1140 L1012,1140 Z"/>
<path id="floor-4" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M948,1184 L972,1184 L972,1217 L948,1217 Z"/>
<path id="wall-tb74a7" {W} d="M1012,1056 L1012,1140 L948,1140 L948,1184"/>
<path id="wall-tcbffd" {W} d="M1036,1056 L1036,1164 L972,1164 L972,1184"/>
<path id="wall-t5e214" {W} d="M1012,1056 L1019,1056"/>
<path id="wall-t363be" {W} d="M1029,1056 L1036,1056"/>
<path id="wall-2" {W} d="M1012,1120 L1019,1120"/>
<path id="wall-3" {W} d="M1029,1120 L1036,1120"/>
<path id="wall-4" {W} d="M992,1140 L992,1147"/>
<path id="wall-5" {W} d="M992,1157 L992,1164"/>
<path id="wall-6" {W} d="M948,1184 L955,1184"/>
<path id="wall-7" {W} d="M965,1184 L972,1184"/>
</g>
</svg>'''
open(p,'w').write(s[:s.index('</defs>')+7]+body+'\n')
