import subprocess
import re
from datetime import datetime

def ping(ip):
    result = subprocess.run(
        ["ping", "-n", "1", "-w", "300", ip],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return "TTL=" in result.stdout

def scan_subnet(base_ip):
    devices = []

    subnet = ".".join(base_ip.split(".")[:3])

    for i in range(1, 255):
        ip = f"{subnet}.{i}"
        if ping(ip):
            devices.append({
                "ip": ip,
                "last_seen": datetime.now()
            })

    return devices