import os
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))
mio_ip = s.getsockname()[0]
s.close()

print(f"\nMy local IP address is: {mio_ip}\n")

base_ip = mio_ip.rsplit('.', 1)[0] + '.'

for i in range(1, 255):
    ip = base_ip + str(i)
    
    risposta = os.system(f"ping -n 1 -w 100 {ip} > nul")
    
    if risposta == 0:
        nome_dispostivo = "Unknown"
        
        try:
            info_host = socket.gethostbyaddr(ip)
            nome_dispostivo = info_host[0]
        except socket.herror:
            pass
        
        print(f"Device found at {ip} - {nome_dispostivo}")

