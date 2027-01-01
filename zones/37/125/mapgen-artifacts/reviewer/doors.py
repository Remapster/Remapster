from PIL import Image,ImageDraw
import subprocess,glob,re
pts=[(832,800),(1216,800),(928,704),(1120,704),(704,900),(1312,900),(704,1086),(1312,1086),(928,896),(1120,896),(928,1088),(1120,1088),(832,1184),(1024,1184),(1216,1184),(928,1280),(1120,1280),(928,1472),(1120,1472),(1024,800),(832,992),(1216,992)]
import json
T=json.load(open('texturemap.main.json')); print({k:(v if len(str(v))<300 else '...') for k,v in T.items()})
