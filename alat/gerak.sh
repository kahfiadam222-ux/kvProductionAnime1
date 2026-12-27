#!/bin/bash
# gerak.sh <keluar.jpg> <video> <mulai dtk> <jumlah frame> <langkah> <kolom> [lebar]
cd /tmp/claude-0/s/171780634141/scratchpad; w=${7:-198}
ffmpeg -v error -y -ss $3 -i $2 -vf "select='not(mod(n\,$5))',scale=$w:-1,tile=$6x$(( ($4+$6-1)/$6 ))" -frames:v 1 -fps_mode passthrough -q:v 3 $1
