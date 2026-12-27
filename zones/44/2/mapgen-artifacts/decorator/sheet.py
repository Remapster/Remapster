from PIL import Image
o=Image.new('RGB',(2220,1520))
for i,v in enumerate(['R0','A','B','C','D','E']): o.paste(Image.open(f'views/{v}/map-500-580-1240-1340-x1.png').convert('RGB'),(i%3*740,i//3*760))
o.save('views/sheet.png')
