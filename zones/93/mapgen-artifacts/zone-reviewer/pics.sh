#!/bin/bash
cd .
: > scratch/list1; : > scratch/list2
v(){ ./mg view 93 $1 --at $2 --yaw $3 --pitch $4 --of zone --height $5 --size 640x480 --out scratch/v_$1_${2/,/_}_$3.png > scratch/v.log 2>&1 || tail -2 scratch/v.log; echo scratch/v_$1_${2/,/_}_$3.png >> scratch/list1; }
v 8 992,1184 0 80 1.5
v 8 1010,1184 270 20 2
v 10 934,1190 0 80 1.5
v 12 984,922 0 80 1.5
v 1 912,1056 130 -35 28
v 2 872,1140 0 -30 28
v 2 856,1228 180 -30 28
v 10 1050,985 45 -10 6
v 2 992,945 0 -30 27
v 10 1056,992 0 60 0
while read m a b; do
  ./xi crop 93 $m $a $b --zoom 3 --maps map 2>/dev/null | tail -1 | awk '{print $1}' >> scratch/list2
done <<E
1 1200,900 1264,960
4 860,840 1070,1010
9 1080,1090 1200,1200
11 890,980 1000,1080
11 1010,1110 1110,1200
15 1010,900 1090,960
15 1070,1010 1150,1170
17 1000,1140 1120,1240
17 1210,870 1300,940
3 850,960 950,1020
3 960,1190 1140,1270
5 720,1090 800,1140
12 750,1050 860,1140
13 1080,1180 1170,1270
E
ls -l $(cat scratch/list1) | wc -l; cat scratch/list2
./mgpy scratch/join.py scratch/shafts.png 1940 $(cat scratch/list1)
./mgpy scratch/join.py scratch/ends.png 1900 $(cat scratch/list2)
