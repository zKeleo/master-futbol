curl -s -o /dev/null localhost:8765/index.html || { cd /home/claude/master-futbol; nohup setsid python3 -m http.server 8765 >/dev/null 2>&1 & sleep 1; }
