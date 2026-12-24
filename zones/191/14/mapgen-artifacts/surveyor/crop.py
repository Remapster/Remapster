from PIL import Image
o=Image.new('RGB',(2260,880))
for i,f in enumerate(('scratch/w1.png','scratch/w2.png')):
    o.paste(Image.open(f).convert('RGB').crop((360,820,500,930)).resize((1120,880),0),(1130*i,0))
o.save('scratch/walls.png')
