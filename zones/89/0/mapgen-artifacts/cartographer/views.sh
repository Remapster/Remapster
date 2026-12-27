v(){ ./mg view 89 0 --at $2 --yaw $3 --pitch $4 --size 800x560 --out views/v$1.png >/dev/null 2>&1 || echo fail $1; }
v hut 685,1590 310 -10; v sky 350,1024 270 0; v skyrocks 480,1000 30 -10; v fort 1165,1005 340 -10; v east 1235,1088 90 0; v tower 1140,1100 40 5; v gate 384,1800 180 0; v post 1255,850 0 -25
