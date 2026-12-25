import subprocess
import platform

hosts = ["8.8.8.8", "1.1.1.1", "google.com"]

for host in hosts:
    if platform.system() == "Windows":
        command = ["ping", "-n", "1", "-w", "1000", host]
    else:
        command = ["ping", "-c", "1", "-W", "1", host]
    result = subprocess.run(command, stdout=subprocess.DEVNULL)
    if result.returncode == 0:
        print(host, "is up")
    else:
        print(host, "is down")
