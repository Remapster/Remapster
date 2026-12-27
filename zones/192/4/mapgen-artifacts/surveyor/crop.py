from PIL import Image
im=Image.open('views/walls-all-tower.png').convert('RGB');s=1200/512
b=[34+226*s,34+145*s,34+286*s,34+245*s]
im.crop([int(x) for x in b]).resize((840,1400),0).save('views/wcrop.png')
f=[Image.open(f'views/{n}.png').convert('RGB').resize((768,576)) for n in 'efgh']
o=Image.new('RGB',(1536,1152))
for i,g in enumerate(f):o.paste(g,(768*(i%2),576*(i//2)))
o.save('views/quad.png')
