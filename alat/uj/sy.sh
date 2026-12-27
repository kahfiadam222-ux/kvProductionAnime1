KK=kk_set TUNGGU=60000 node shotq.mjs "evo.html?id=tirta&k=2&s=2.35&w=230&h=320&hd=90,130&bl=3,3&p2=diam&ny=.05" uj/lv1/s.png 1080 751 2>&1 | grep -v "Shadow\|404\|Canvas2D" | cut -c1-300 | head -5
