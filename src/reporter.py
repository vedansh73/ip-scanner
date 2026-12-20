import json
from datetime import datetime, timezone
from pathlib import Path
from . import __author__, __discord__, __website__

def save_reports(report: dict, out_json: str | None = None, out_md: str | None = None):
    if out_json:
        Path(out_json).write_text(json.dumps(report, indent=2), encoding="utf-8")
    if out_md:
        lines = [
            "# IP Scope Scan Report",
            f"- Developer: {__author__} ({__website__} | {__discord__})",
            f"- Generated: {datetime.now(timezone.utc).isoformat()}",
        ]
        for h in report["hosts"]:
            lines.append(f"## {h['ip']} (PTR: {h.get('ptr') or 'N/A'})")
            for p in h["ports"]:
                if p["open"]:
                    lines.append(f"- Port {p['port']} ({p['service']}) {p['latency_ms']}ms {p.get('banner') or ''}")
        Path(out_md).write_text("\n".join(lines), encoding="utf-8")
