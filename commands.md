# Useful Network Commands

Basic commands I use for network troubleshooting.

## Cisco IOS
- show ip interface brief - interface status and IP addresses
- show ip route - routing table
- show ip ospf neighbor - OSPF neighbors
- show ip bgp summary - BGP neighbors status
- show vlan brief - VLAN list
- show interfaces status - switch ports status
- show running-config - current configuration
- ping and traceroute - connectivity checks

## Linux
- ip a - IP addresses
- ip route - routing table
- ping -c 4 8.8.8.8 - connectivity check
- ss -tuln - open ports
- dig google.com - DNS check
- tail -f /var/log/syslog - live log view
- grep ERROR logfile - search errors in a log

## Windows
- ipconfig /all - IP configuration
- ping 8.8.8.8 - connectivity check
- tracert 8.8.8.8 - route to a host
- nslookup google.com - DNS check
- netstat -ano - open ports and connections
