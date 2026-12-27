from PIL import Image
o=Image.new('RGB',(1500,1000))
for i,n in enumerate(['s1','w1','p45','w2']):
    pass
a=[Image.open('views/s1.png').convert('RGB').resize((750,750)),Image.open('views/w2.png').convert('RGB').resize((750,750))]
for i,g in enumerate(a):o.paste(g,(750*i,0))
o.save('views/pair.png')
