s=open('scratch/draw.py').read()
i=s.index('C=[');j=s.index('\n',i)
s=s[:i]+'''C=["M960,1017 L946,1016 L934,1014 L926,1012 L926,1031 L944,1030 L960,1031 Z","M1113,1056 L1110,1040 L1106,1022 L1133,1022 L1131,1040 L1127,1056 Z","M1216,1274 L1228,1274 L1241,1274 L1247,1279 L1256,1283 L1248,1296 L1240,1289 L1230,1287 L1216,1287 Z","M1063,1376 L1064,1388 L1066,1398 L1073,1410 L1055,1410 L1057,1400 L1054,1393 L1050,1384 L1049,1376 Z"]'''+s[j:]
s=s.replace('data-layer="context" d','data-layer="context" data-covered="no" d')
open('scratch/draw.py','w').write(s)
