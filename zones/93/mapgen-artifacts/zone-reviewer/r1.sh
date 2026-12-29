: > scratch/list1; : > scratch/list2
c(){ ./xi crop 93 $1 $2 $3 --zoom $4 --maps map 2>/dev/null | tail -1 | awk '{print $1}' >> scratch/$5; }
c 1 780,900 1090,1140 3 list1
c 2 660,1080 980,1300 3 list1
c 8 980,900 1130,1070 3 list1
c 10 960,900 1150,1080 3 list1
c 12 910,970 1080,1080 3 list1
c 13 970,840 1140,950 3 list1
c 14 960,900 1150,1080 3 list1
c 16 810,960 1200,1200 3 list2
c 18 900,900 1080,1080 3 list2
c 7 900,880 1100,1080 3 list2
c 5 880,920 1080,1070 3 list2
c 6 940,1000 1180,1110 3 list2
c 15 960,890 1160,1330 2 list2
c 11 890,900 1170,1200 2 list2
c 9 930,890 1200,1200 2 list2
c 3 1560,150 1700,260 3 list2
./mgpy scratch/join.py scratch/r1a.png 1900 $(cat scratch/list1)
./mgpy scratch/join.py scratch/r1b.png 1900 $(cat scratch/list2)
: > scratch/list3
for m in 1 2 5 6 7 8 9 10 11 12 13 14 15 16 18; do ./xi crop 93 $m E-5 J-12 --zoom 1 --maps map 2>/dev/null | tail -1 | awk '{print $1}' >> scratch/list3; done
./mgpy scratch/join.py scratch/r1c.png 3900 $(cat scratch/list3)
