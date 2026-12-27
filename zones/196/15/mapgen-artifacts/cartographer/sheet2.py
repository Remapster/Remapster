from PIL import Image; import glob
o=Image.new('RGB',(1600,280))
for i,k in enumerate('abcd'): o.paste(Image.open(glob.glob(f'scratch/{k}/*.png')[0]).convert('RGB'),(i*400,0))
o.save('views/f7.png')
