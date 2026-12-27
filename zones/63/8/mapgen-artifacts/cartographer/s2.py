from PIL import Image
im=Image.open('preview/map.png').convert('RGB')
for n,p in dict(bridge=(1024,938),cl35=(990,915),cl42=(950,925),cl46=(930,932),cl50=(910,940),cl57=(885,951),sw=(882,966),tun50=(833,1040),pA=(800,1055),pB=(863,1120),e1310=(1408,1300),e1360=(1408,1360),ne50=(1440,1408),loop=(705,1320),we=(606,1536),n=(1024,720),e=(1280,1120)).items(): print(n,'%02x%02x%02x'%im.getpixel((p[0]*2,p[1]*2)),end=' ')
print()
