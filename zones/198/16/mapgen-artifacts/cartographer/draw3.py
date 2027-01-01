import re
s=open('scratch/draw_pillars.py').read()
a=s.index('P=[');b=s.index("s=open('out/drawing.svg')")
new="""P=[('west-caves','floor-2','1139,885 1145,886 1148,890 1147,895 1143,898 1137,896 1135,890'),
('east-caves','floor-3','1199,1008 1205,1009 1208,1013 1205,1018 1199,1018 1196,1013'),
('east-caves','floor-3','1356,1033 1361,1034 1363,1038 1361,1043 1356,1043 1353,1038')]
"""
s=s[:a]+new+s[b:]
s=s.replace('id="wall-10"\' not','id="wall-20"\' not').replace('enumerate(P,10)','enumerate(P,20)')
exec(s)
