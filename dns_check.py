import socket

hosts = ["google.com", "github.com", "linkedin.com"]

for host in hosts:
    try:
        ip = socket.gethostbyname(host)
        print(host, "->", ip)
    except socket.gaierror:
        print(host, "-> DNS failed")






