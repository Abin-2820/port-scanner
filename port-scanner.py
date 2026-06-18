import socket
import sys

if len(sys.argv)!=2:
    print(f"usage: python3 {sys.argv[0]} <IP address>")
    exit()
ipAddress = sys.argv[1]
ports = range(1, 1001)

print(f"\nscanning {ipAddress} | {len(ports)} ports\n")

for port in ports:
    s = socket.socket()
    s.settimeout(3)
    result = s.connect_ex((ipAddress, port))
    if result == 0:
        print(f"{port} is open")
    s.close()


print(f"\n[*] Done.")
