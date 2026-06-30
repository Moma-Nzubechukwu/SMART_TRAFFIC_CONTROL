import requests
from concurrent.futures import ThreadPoolExecutor

SERVER_TEXT = "mct491group2server"
PORT = 5000
TIMEOUT = 0.3

NETWORKS = [
    "172.18.2",
    "192.168.1",
    "192.168.0",
    "10.42.0",
]


def check_ip(ip):
    try:
        r = requests.get(f"http://{ip}:{PORT}/", timeout=TIMEOUT)
        if r.status_code == 200 and r.text.strip() == SERVER_TEXT:
            return ip
    except:
        pass
    return None


def discover_server():
    ips = []

    for network in NETWORKS:
        for i in range(1, 255):
            ips.append(f"{network}.{i}")

    with ThreadPoolExecutor(max_workers=100) as executor:
        for result in executor.map(check_ip, ips):
            if result:
                return result

    return None


server = discover_server()

print(server)