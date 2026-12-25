import ipaddress

network = input("Enter network, for example 192.168.1.0/24: ")
net = ipaddress.ip_network(network, strict=False)

print("Network:", net.network_address)
print("Broadcast:", net.broadcast_address)
print("Netmask:", net.netmask)
print("Total hosts:", net.num_addresses - 2)
