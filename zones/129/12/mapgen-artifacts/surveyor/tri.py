from PIL import Image
o=Image.new('RGB',(2400,900))
for i,f in enumerate(['views/walls-all-cave.png','scratch/w1.5.png','scratch/w2.png','scratch/w3.png']):
    o.paste(Image.open(f).convert('RGB').crop((550,550,705,745)).resize((600,755),Image.LANCZOS),(i*600,0))
o.save('scratch/tri.png')
