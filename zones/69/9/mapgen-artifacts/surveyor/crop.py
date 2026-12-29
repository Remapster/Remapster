from PIL import Image
im=Image.open('views/walls-all-tunnels.png');print(im.size)
im.crop((430,520,860,770)).resize((1720,1000),3).save('scratch/walls-crop.png')
