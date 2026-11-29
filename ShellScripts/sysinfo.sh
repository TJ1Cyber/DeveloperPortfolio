#!/bin/bash

echo "=================================="
echo "       SYSTEM INFORMATION"
echo "=================================="

echo ""
echo "DATE AND TIME:"
date

echo ""
echo "USERNAME:"
whoami

echo ""
echo "HOSTNAME:"
hostname

echo ""
echo "OPERATING SYSTEM:"
cat /etc/os-release | grep PRETTY_NAME

echo ""
echo "KERNEL:"
uname -r

echo ""
echo "CPU INFORMATION:"
lscpu | grep "Model name"

echo ""
echo "MEMORY INFORMATION:"
free -h

echo ""
echo "DISK INFORMATION:"
df -h /

echo ""
echo "NETWORK INFORMATION:"
ip -brief address

echo ""
echo "SYSTEM UPTIME:"
uptime

echo ""
echo "=================================="
echo "       SYSTEM CHECK COMPLETE"
echo "=================================="
