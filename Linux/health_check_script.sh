#!/bin/bash
 
echo "================================"
echo "       LINUX HEALTH CHECK"
echo "================================"
 
echo ""
echo "1. Hostname:"
hostname
 
echo ""
echo "2. OS Version:"
cat /etc/os-release
 
echo ""
echo "3. Kernel Version:"
uname -r
 
echo ""
echo "4. CPU Usage:"
top -bn1 | grep "%Cpu"
 
echo ""
echo "5. Memory Usage:"
free -h
 
echo ""
echo "6. Disk Usage:"
df -h
 
echo ""
echo "7. Top 5 Processes:"
ps aux --sort=-%cpu | head -n 6
 
echo ""
echo "8. Mounted Filesystems:"
mount | column -t
 
echo ""
echo "9. IP Address:"
hostname -I
 
echo ""
echo "10. System Uptime:"
uptime
 
echo ""
echo "================================"
echo "     HEALTH CHECK COMPLETED"
echo "================================"
 
