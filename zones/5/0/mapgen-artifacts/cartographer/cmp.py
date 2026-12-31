from PIL import Image, ImageChops
a=Image.open('scratch/before/preview.png').convert('RGB'); b=Image.open('preview/map.png').convert('RGB')
k=a.width/2048; print(a.size,b.size)
box=tuple(int(v*k) for v in (675,1030,925,1245))
print('falls diff',ImageChops.difference(a.crop(box),b.crop(box)).getextrema())
w=Image.new('RGB',((box[2]-box[0])*2,box[3]-box[1])); w.paste(a.crop(box),(0,0)); w.paste(b.crop(box),(box[2]-box[0],0)); w.save('scratch/falls.png')
