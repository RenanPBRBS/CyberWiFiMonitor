import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed

def ping(ip):
    result = subprocess.run(
        ["ping", "-n", "1", "-w", "200", ip],
        capture_output=True,
        text=True
    )

    if "TTL=" in result.stdout.upper():
        return ip

    return None

prefix = "192.168.11"

ips = [f"{prefix}.{i}" for i in range(1, 255)]

online = []

with ThreadPoolExecutor(max_workers=100) as executor:

    futures = [executor.submit(ping, ip) for ip in ips]

    for future in as_completed(futures):

        result = future.result()

        if result:
            online.append(result)

print("\nDispositivos encontrados:\n")

for ip in sorted(online):
    print(ip)