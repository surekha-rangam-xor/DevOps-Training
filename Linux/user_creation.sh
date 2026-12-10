#!/bin/bash
 
echo "================================"
echo "       USER CREATION"
echo "================================"
 
read -p "Enter username: " username
 
if id "$username" &>/dev/null; then
 
    echo "User already exists!"
 
else
 
    sudo useradd -m "$username"
 
    if [ $? -eq 0 ]; then
        echo "User created successfully!"
        sudo passwd "$username"
    else
        echo "User creation failed!"
    fi
 
fi
