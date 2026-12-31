import re
s=open('scratch/build.py').read()
a=s.index('T=[');b=s.index('for k,(s,x,y,f)')
s=s[:a]+"""T=[('tree',952,755,.95),('bush-3',914,774,1),
('tree',1397,1057,1.05),('bush-3',1362,1077,1),('bush-3',1380,1098,.92),
('bush-3',1292,1098,.92),
('tree',1040,1183,.95),('tree',1077,1208,.92),
('tree',932,1077,.95),('bush-3',953,1096,.92),
('tree',1092,1138,.92),
('tree',1170,1314,.95)]
"""+s[b:]
open('scratch/build.py','w').write(s)
