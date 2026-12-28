cd .
./mgpy scratch/build.py && ./mg compose 52/1 --preview 2>&1 | tail -25 && ./xi crop 52 1 640,610 1340,1340 --zoom 2 --maps height-overlay:ground | tail -1; ./xi crop 52 1 640,610 1340,1340 --zoom 2 --maps map | tail -1
