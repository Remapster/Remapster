import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
west=P("1178,1074 1174,1060 1168,1040 1150,1030 1133,1026 1140,985 1138,951 1129,933 1109,919 1075,917 1021,928 986,928 934,939 898,939 863,933 837,917 840,897 838,877 822,861 802,851 781,850 773,810 771,775 780,722 780,687 777,669 769,643 751,627 728,616 714,595 709,578 725,570 730,545 727,521 716,508 705,504 707,496 719,461 724,440 750,416 810,404 843,404 874,414 906,432 916,441 926,461 931,495")
mid=P("931,495 939,528 933,562 925,594 913,614 894,626")
east=P("894,626 880,644 873,668 876,686 876,722 868,775 870,809 879,827 899,841 944,841 950,850 962,857 975,857 987,847 990,832 1022,832 1074,821 1110,821 1145,827 1160,837 1156,850 1155,866 1160,886 1168,901 1185,911 1196,921 1205,920 1214,907 1225,908 1229,920 1235,950 1237,985 1228,1038 1229,1074")
ctx=P("1178,1074 1229,1074 1235,1091 1261,1126 1279,1162 1182,1161 1164,1126 1150,1106 1160,1104 1170,1092")
plat=P("810,585 810,546 794,530 784,514 784,484 798,467 815,458 841,458 858,467 872,484 872,514 862,530 846,546 846,585")
L1=[p for p in plat if p[1]<585]+[(846,572),(810,572)]
d=lambda pts,z='':'M'+' L'.join(f'{x},{y}' for x,y in pts)+z
# split west rim where tunnel meets arena
i=west.index((769,643)); a,b=west[:i+1],west[i:]
j=east.index((880,644)); 
g=f'''<g id="arena" data-name="Arena">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(west+mid[1:]+east[1:],' Z')}"/>
<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L1" d="{d(L1,' Z')}"/>
<path id="wall-1" class="rm-s-wall" data-layer="walls" d="{d(b)}"/>
<path id="wall-t65cb8" class="rm-s-wall" data-layer="walls" d="{d(mid)}"/>
<path id="ledge-t3f38b" class="rm-s-wall_built" data-layer="walls" d="{d(plat)}"/>
</g>
<g id="tunnel" data-name="Tunnel">
<path id="floor-3" class="rm-f-floor_field" data-layer="context" d="{d(ctx,' Z')}"/>
<path id="wall-2" class="rm-s-wall" data-layer="walls" d="{d(a)}"/>
<path id="wall-3" class="rm-s-wall" data-layer="walls" d="{d(east)}"/>
</g>
'''
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
