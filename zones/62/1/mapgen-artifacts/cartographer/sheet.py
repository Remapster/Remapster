try:
    from PIL import Image
    import glob
    fs=sorted(glob.glob('scratch/t*/map-*.png')); I=[Image.open(f).convert('RGB') for f in fs]
    o=Image.new('RGB',(1090,850))
    for i,m in enumerate(I): o.paste(m,((i%2)*545,(i//2)*425))
    o.save('scratch/sheet.png'); print(fs)
except Exception as e: print(e)
