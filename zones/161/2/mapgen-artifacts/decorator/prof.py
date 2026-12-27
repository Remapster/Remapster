from PIL import Image
import numpy as np
im=np.array(Image.open('heightmap.halls.webp').convert('RGBA')).astype(int)[:,:,0]
h=lambda x,y: round(im[int(y*2),int(x*2)]*.3141-11.95,1)
def v(n,x,a,b): print(n,[(y/2,h(x,y/2)) for y in range(a*2,b*2)])
def u(n,y,a,b): print(n,[(x/2,h(x/2,y)) for x in range(a*2,b*2)])
v('westmid',864,890,966); v('westwalk',848,890,966); v('north',992,749,808); v('south',992,1176,1235); u('keep',992,686,850); v('tower',860,786,808); v('mid',967,943,964); v('midS',967,1020,1042); v('towerS',860,1176,1198); v('westmidS',864,1018,1092)
print('=====')
def ends(n,f,a,b):
  vals=[(t/2,f(t/2)) for t in range(a*2,b*2)]
  ch=[t for (t,z),(t2,z2) in zip(vals,vals[1:]) if abs(z2-z)>.2]
  print(n,'changes',ch[0],ch[-1],len(ch),'z',vals[0][1],vals[-1][1]); print('  ',[z for t,z in vals][:60])
for n,x,a,b in [('westmid',864,888,970),('westmidS',864,1014,1096),('westwalk',848,888,970),('north',992,750,810),('south',992,1174,1234),('tower',860,786,808),('mid',967,942,964),('midS',967,1021,1042),('towerS',860,1176,1198)]: ends(n,lambda y:h(x,y),a,b)
ends('keep',lambda x:h(x,992),688,846)
