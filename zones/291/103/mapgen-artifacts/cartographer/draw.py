p="M848 829 L902 833 L958 826 L1016 831 L1078 825 L1134 830 L1192 827 L1212 840 L1218 886 L1212 942 L1219 1000 L1213 1058 L1218 1112 L1212 1164 L1215 1196 L1200 1213 L1150 1211 L1094 1218 L1036 1211 L976 1217 L920 1211 L866 1215 L838 1208 L830 1180 L835 1124 L827 1066 L834 1008 L828 950 L834 892 L830 848 Z"
g=f'''<g id="clearing" data-name="Clearing">
<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" d="{p}"/>
<path id="wall-1" data-layer="walls" class="rm-s-wall" d="{p}"/>
</g>
</svg>'''
s=open('drawing.svg').read()
i=s.rindex('</svg>')
open('out/drawing.svg','w').write(s[:i]+g+'\n')
