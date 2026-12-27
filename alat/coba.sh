#!/bin/bash
# coba.sh <keluar.jpg> "resep dx dw frame idx,.." ... : kompilasi ulang lalu simulasi sedang
cd /home/user/kartun-kisah/scripts/unsur && g++ -O3 -march=native -ffast-math -fopenmp -std=c++17 -o /tmp/claude-0/s/171780634141/scratchpad/unsur unsur.cpp 2>&1 | grep -E "error" | head; cd /tmp/claude-0/s/171780634141/scratchpad; ./dua.sh "$@"
