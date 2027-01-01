import re
p='out/report.md'; s=open(p,encoding='utf-8').read()
s=s.replace('The outer walls of the low terrace (the lower hall, H-7 to H-8) have','The outer walls of the low terrace (the lower hall, H-7 to H-8), wall-1, wall-tc6f88 and wall-t3059b, have')
s,n=re.subn(r'- The three outer walls of the terrace.*\n','- Only that mark on the three walls; no shape or id changed.\n',s); assert n==1
s=s.replace('- Nothing else in the drawing was touched.\n','')
s=s.replace('## Checks','- At the two outer corners, (961, 929) and (1087, 929), the grid lines show through the pale line as a small darker spot. That is not a fault of the drawing.\n\n## Checks').replace('(Z-01).\n\n- At','(Z-01).\n- At')
open(p,'w',encoding='utf-8').write(s)
