import sys
from PIL import Image
a=Image.open(sys.argv[1]).convert('RGB');print(a.size);a.thumbnail((1950,1950));a.save(sys.argv[2])
