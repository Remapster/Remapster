: > scratch/list1
v(){ ./mg view 93 $1 --at $2 --yaw $3 --pitch $4 --of zone --height $5 --size 640x480 --out scratch/w_$1_${2/,/_}_$3.png > scratch/v.log 2>&1 || tail -2 scratch/v.log; echo scratch/w_$1_${2/,/_}_$3.png >> scratch/list1; }
v 1 858,1020 0 -15 30
v 14 1052,960 0 -15 6
v 18 990,955 0 -15 6
v 10 1055,955 0 -15 6
v 16 1052,1020 0 -15 6
v 2 864,1150 0 -15 30
v 1 905,1048 90 -15 30
v 18 1035,985 90 -15 6
./mgpy scratch/join.py scratch/niches.png 1940 $(cat scratch/list1)
: > scratch/list2
while read m a b; do ./xi crop 93 $m $a $b --zoom 4 --maps map,height 2>/dev/null | tail -1 | awk '{print $1}' >> scratch/list2; done <<E
1 810,970 950,1070
10 980,905 1140,1075
16 1010,975 1140,1070
E
./mgpy scratch/join.py scratch/nmaps.png 1600 $(cat scratch/list2)
