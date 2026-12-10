#!/bin/bash
 
echo "================================"
echo "    SERVICE HEALTH CHECK"
echo "================================"
 
read -p "Enter service name: " service
 
if systemctl is-active --quiet "$service"; then
 
    echo "$service service is RUNNING"
 
else
 
    echo "$service service is NOT RUNNING"
 
fi
