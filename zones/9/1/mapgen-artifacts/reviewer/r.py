# can one walk exit -> lift on level-0/ledge floor only, never over the pit? walls + hall ledges as barriers, drawn floor of hall L0 blocked
import re,numpy as np
from PIL import Image,ImageDraw
from collections import deque
import xml.etree.ElementTree as ET
ns='{http://www.w3.org/2000/svg}'
S=4;X0,Y0=820,820;W,H=600*S,410*S
from svgpathtools import parse_path
