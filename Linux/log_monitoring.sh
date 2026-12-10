#!/bin/bash
 
LOG_FILE="/var/log/syslog"
 
echo "================================"
echo "       LOG MONITORING"
echo "================================"
 
if [ -f "$LOG_FILE" ]; then
 
    echo "Checking recent log messages..."
 
    echo ""
    echo "Last 10 log entries:"
    tail -n 10 "$LOG_FILE"
 
    echo ""
    echo "Error and failure messages:"
    grep -iE "error|failed" "$LOG_FILE" | tail -n 10
 
else
    echo "Log file not found: $LOG_FILE"
fi
