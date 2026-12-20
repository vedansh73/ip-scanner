import ipaddress

def expand_targets(target: str, allow_private: bool = False, max_hosts: int = 256):
    raw = target.strip()
    if "/" in raw:
        net = ipaddress.ip_network(raw, strict=False)
        hosts = list(net.hosts()) if net.num_addresses > 2 else [net.network_address]
    else:
        hosts = [ipaddress.ip_address(raw)]
    if len(hosts) > max_hosts:
        raise ValueError("Target count exceeds max_hosts")
    for h in hosts:
        if (h.is_private or h.is_loopback or h.is_link_local) and not allow_private:
            raise ValueError("Non-public IP blocked; pass --allow-private")
    return hosts
