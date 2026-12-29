from lib import *
B=(1235,1015,1395,1195)
E=els(); F=[a for a in E if a['id'].startswith('floor') and a['data-layer']!='context']
tor=shapely.union_all([poly(a) for a in F if a['id'] not in('floor-200','floor-100') and poly(a).intersects(shapely.box(*B))])
gr=poly([a for a in F if a['id']=='floor-200'][0])
T=rast(tor,B);G=rast(gr,B)
h=H('L0',B);h1=H('L1',B);M=np.isfinite(h);M1=np.isfinite(h1)
np.savez('scratch/tor.npz',T=T,G=G,h=h,h1=h1)
D=T|G
print('px2: data',M.sum()/16,'drawn',D.sum()/16,'both',(M&D).sum()/16,'data only',(M&~D).sum()/16,'drawn only',(D&~M).sum()/16)
im=np.zeros(M.shape+(3,),np.uint8)+110
im[M&T]=(235,200,130);im[M&G]=(120,190,120);im[(M|M1)&~D]=(220,30,30);im[~(M|M1)&D]=(40,80,255);im[M1&~M&D]=(255,0,255)
Image.fromarray(im).resize((im.shape[1]*2,im.shape[0]*2),0).save('views/tordiff.png')
for n,m in(('data only',(M|M1)&~D),('drawn only',D&~(M|M1))):
    r,_=comps(m,B,16);print(n,len(r))
    for q in r[:25]:print('  %.1f  (%.0f,%.0f)-(%.0f,%.0f)'%q[:5])
