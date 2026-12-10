#!/bin/bash
 
echo "================================"
echo "       SYSTEM INFORMATION"
echo "================================"
 
echo ""
echo "1. OPERATING SYSTEM DETAILS"
echo "---------------------------"
 
uname -a
 
echo ""
cat /etc/os-release
 
echo ""
echo "2. RAM STATISTICS"
echo "-----------------"
 
free -h
 
echo ""
echo "3. MOUNTED DISKS"
echo "----------------"
 
df -h
 
echo ""
echo "================================"
echo "      SCRIPT EXECUTION DONE"
echo "================================"
