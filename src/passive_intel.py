import json, socket, time, urllib.request

SERVICES = {21: "ftp", 22: "ssh", 53: "dns", 80: "http", 443: "https", 8080: "http-alt"}

def reverse_dns(ip: str, timeout: float = 2.0):
    socket.setdefaulttimeout(timeout)
    try:
        return socket.gethostbyaddr(ip)[0]
    except Exception:
        return None

def fetch_rdap(ip: str, timeout: float = 4.0):
    try:
        with urllib.request.urlopen(f"https://rdap.arin.net/registry/ip/{ip}", timeout=timeout) as r:
            return json.loads(r.read().decode("utf-8", errors="replace"))
    except Exception:
        return None

def check_port(ip: str, port: int, timeout: float = 1.5, banner: bool = False):
    start = time.perf_counter()
    try:
        with socket.create_connection((ip, port), timeout=timeout) as conn:
            msg = None
            if banner:
                try:
                    if port in (80, 8080):
                        conn.sendall(f"HEAD / HTTP/1.0\r\nHost: {ip}\r\n\r\n".encode())
                    data = conn.recv(256).decode("utf-8", errors="replace").splitlines()
                    msg = data[0][:120] if data else None
                except Exception:
                    pass
            return {"port": port, "service": SERVICES.get(port, "unknown"), "open": True, "latency_ms": round((time.perf_counter() - start) * 1000, 2), "banner": msg}
    except Exception:
        return {"port": port, "service": SERVICES.get(port, "unknown"), "open": False, "latency_ms": None, "banner": None}
