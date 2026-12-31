from PIL import Image
import glob
im=[Image.open(glob.glob(f'scratch/{k}/*.png')[0]).convert('RGB') for k in 'abcd']
o=Image.new('RGB',(1130,1130))
for i,x in enumerate(im): o.paste(x,((i%2)*570,(i//2)*570))
o.save('scratch/tile.png')
