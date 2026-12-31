./mgpy scratch/draw.py && ./mg compose 144/101 --preview 2>&1 | tail -30
./xi crop 144 101 380,540 1770,1470 --maps map | grep views/; ./xi crop 144 101 380,540 1770,1470 --maps texture-overlay --ids drawing | grep views/
