import argparse, json
from concurrent.futures import ThreadPoolExecutor
from .passive_intel import check_port, fetch_rdap, reverse_dns
from .reporter import save_reports
from .validator import expand_targets

def parse_ports(raw):
    ports = set()
    for item in raw:
        for tok in item.split(","):
            tok = tok.strip()
            if not tok:
                continue
            if "-" in tok:
                a, b = map(int, tok.split("-", 1))
                ports.update(range(a, b + 1))
            else:
                ports.add(int(tok))
    return sorted(ports)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--ports", nargs="+", default=["80,443"])
    ap.add_argument("--allow-private", action="store_true")
    ap.add_argument("--banners", action="store_true")
    ap.add_argument("--rdap", action="store_true")
    ap.add_argument("--output")
    ap.add_argument("--md")
    args = ap.parse_args()
    hosts = expand_targets(args.target, args.allow_private)
    ports = parse_ports(args.ports)
    rows = []
    for h in hosts:
        ip = str(h)
        ptr = reverse_dns(ip)
        rdap = fetch_rdap(ip) if args.rdap else None
        with ThreadPoolExecutor(max_workers=16) as ex:
            ps = list(ex.map(lambda p: check_port(ip, p, banner=args.banners), ports))
        rows.append({"ip": ip, "ptr": ptr, "rdap": rdap, "ports": ps})
    report = {"hosts": rows}
    save_reports(report, args.output, args.md)
    if not args.output and not args.md:
        print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
