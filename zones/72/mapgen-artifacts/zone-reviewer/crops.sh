#!/bin/bash
r() { ./xi crop 72 $1 $2 $3 --zoom 4 --maps map,texture,height 2>&1 | grep sheet; }
r 1 G-7 I-9; r 2 G-7 I-9; r 3 G-7 I-9; r 4 G-7 I-9
r 5 J-8 K-9; r 5 F-7 H-8; r 5 G-5 H-7
r 6 G-7 I-9; r 7 G-7 I-9; r 8 G-7 I-9; r 9 G-7 I-9; r 10 G-7 I-9; r 11 G-7 I-9; r 12 G-6 H-8; r 12 I-8 K-10
