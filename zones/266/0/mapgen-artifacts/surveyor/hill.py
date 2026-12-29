import re,numpy as np
from PIL import Image
from scipy import ndimage as nd
D=np.array(Image.open('views/ravine-depth-0-0-512.png').convert('RGB')).astype(float)
C=np.array(Image.open('views/ravine-cover-0-0-512.png').convert('RGB')).astype(int)
S=1600/512;O=34
# colour -> height, calibrated on the probed points
P=[(float(a),float(b),float(h)) for a,b,h in re.findall(r'at \(([\d.-]+), ([\d.-]+)\)(?:(?!\nprobe )[\s\S])*?top surface \(as rendered\): h (-?[\d.]+)',open('scratch/marks.txt').read())]
L=D.sum(2)
xs=[];hs=[]
for u,v,h in P:
  xs.append(L[int(O+v*S),int(O+u*S)]);hs.append(h)
xs=np.array(xs);hs=np.array(hs)
co=np.polyfit(xs,hs,5);print('calib residual median',np.median(abs(np.polyval(co,xs)-hs)),'p90',np.percentile(abs(np.polyval(co,xs)-hs),90))
o=np.argsort(xs)
H=np.polyval(co,L)
blue=(C[...,2]>200)&(C[...,0]<110)&(C[...,1]>150)
green=(C[...,1]>170)&(C[...,0]<90)&(C[...,2]<110)
grid=lambda a,u0,v0,u1,v1,st:None
lab,n=nd.label(nd.binary_opening(blue,iterations=1))
for i,sl in enumerate(nd.find_objects(lab),1):
  m=lab[sl]==i;a=m.sum()[path]
  if a<60: continue
  M=lab==i;h=np.median(H[M])
  ring=nd.binary_dilation(M,iterations=22)&green
  hr=H[ring]
  q=np.percentile(hr,[5,50,95]).round() if len(hr)>50 else '-'
  y,x=sl
  print(i,'box',[round((x.start-O)/S),round((y.start-O)/S),round((x.stop-O)/S),round((y.stop-O)/S)],'mu2 %.0f'%a,'h med %.0f p5 %.0f p95 %.0f'%(h,*np.percentile(H[M],[5,95])),'reached floor within 7 mu: h',q)
np.save('scratch/H.npy',H)
