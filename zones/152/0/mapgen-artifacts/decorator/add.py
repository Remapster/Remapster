import subprocess
G="rm-f-rock"
R="rm-f-paper"
P='M906,1008 L912,1003 L925,1003 L929,1012 L925,1020 L925,1025 L932,1032 L942,1033 L951,1032 L954,1037 L951,1041 L944,1041 L942,1036 L936,1035 L932,1040 L933,1055 L930,1058 L927,1055 L929,1046 L924,1034 L919,1026 L918,1022 L915,1019 L911,1019 L906,1014 Z'
S=[
('dark-ground',"landmarks",G,P),
('dark-ground-west',"landmarks",G,'M901,1030 L907,1028 L914,1034 L907,1038 L901,1037 Z'),
('dark-ground-east',"landmarks",G,'M940,1008 L948,1004 L952,1006 L951,1010 L943,1009 Z'),
('tube-east-inside',"decorations","rm-f-paper",'M951,1050 L966,1050 L978,1052 L987,1053 L987,1060 L978,1061 L966,1062 L951,1062 Z'),
('tube-east-ring',"decorations","rm-s-decoration",'M960,1050 L961,1056 L960,1062'),
('rubble-1',"decorations",R,'M919,1042 L926,1043 L925,1046 L919,1045 Z'),
('rubble-2',"decorations",R,'M935,1046 L939,1046 L937,1049 Z'),
('rubble-3',"decorations",R,'M922,1077 L927,1075 L928,1078 L923,1080 Z'),
('rubble-4',"decorations",R,'M933,1070 L935,1072 L934,1076 L931,1078 L932,1074 Z'),
('altar-crystals',"landmarks","rm-f-paper rm-s-decoration",'M914,1016 L914,1003 L917,1000 L921,1003 L921,1016 Z M914,1016 L909,1016 L907,1009 L910,1007 L914,1011 M921,1016 L925,1016 L928,1010 L925,1008 L921,1011'),
('crystals-small',"landmarks","rm-f-paper rm-s-decoration",'M946,1039 L945,1033 L947,1031 L949,1033 L949,1039 Z'),
]
for i,l,c,d in S:
    subprocess.run(['./mgpy','svgq.py','add','altar-room',f'<path id="{i}" data-layer="{l}" class="{c}" d="{d}"/>'],check=True)
subprocess.run(['./mgpy','svgq.py','add','altar-room','<use id="one-way-north" data-layer="decorations" href="#rm-one-way" x="821" y="850" width="112" height="40" transform="rotate(-90 865 871)"/>'],check=True)
