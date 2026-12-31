cd .
python3 scratch/open.py "$2" "$3" && ./mg compose 54/10 --preview --role decorator | tail -3
./xi crop 54 10 1400,1100 1760,1440 --zoom 3 --maps map --out scratch/$1.png | tail -1; ./xi crop 54 10 400,1380 660,1600 --zoom 4 --maps map --out scratch/$1.png | tail -1
