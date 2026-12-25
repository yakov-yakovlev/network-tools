import socket

host = input("Enter host or IP: ")
ports = [22, 80, 443, 3389]

for port in ports:
    sock = socket.socket()
    sock.settimeout(1)
    result = sock.connect_ex((host, port))
    if result == 0:
        print("Port", port, "is open")
    else:
        print("Port", port, "is closed")
    sock.close()
