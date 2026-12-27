cd .
./mgpy scratch/build.py && ./mgpy svgq.py decor-check; ./mg compose 33/0 --preview --role decorator
./xi crop 33 0 330,360 1720,1780 --maps map,gamemap-decor --out scratch/p
./xi crop 33 0 720,790 1330,1450 --zoom 2 --maps texture-decor,map --out scratch/p
