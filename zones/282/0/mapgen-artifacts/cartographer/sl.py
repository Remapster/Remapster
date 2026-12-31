import numpy as np
from PIL import Image
z=-10.57+np.asarray(Image.open('heightmap.field.webp').convert('L')).astype(float)*.1502
def s(y,x0,x1,st=3): print(y,' '.join('%d:%.1f'%(x,z[y,x]) for x in range(x0,x1,st)))
print('N field, east bank')
for y in (800,820,840,860,880,900,920): s(y,1015,1070,4)
print('S field, west bank')
for y in range(1105,1185,10): s(y,950,996)
print('N field, west'); 
for y in (760,775,790,850,880,900,920,940,960): s(y,850,935,6)
print('S field NE bank, columns')
for x in (1130,1150,1170,1190,1210): print(x,' '.join('%d:%.1f'%(y,z[y,x]) for y in range(1090,1170,5)))
