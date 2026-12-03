from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json, re, os

ROOT = Path(__file__).resolve().parent / "telecom-analytics-website"
OUTPUT = Path(r"C:\telecom-data\telecom-output\part-r-00000")

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        if self.path.startswith("/api/data"):
            if not OUTPUT.exists():
                self.send_error(404, "Hadoop output file not found. Run the Hadoop job first.")
                return
            towers = []
            total = success = failed = dropped = duration_sum = 0
            for line in OUTPUT.read_text(encoding="utf-8").splitlines():
                m = re.match(r"^\s*(\S+)\s+Total=(\d+),\s*Success=(\d+),\s*Failed=(\d+),\s*Dropped=(\d+),\s*AvgDuration=(\d+)\s*$", line)
                if not m:
                    continue
                name, calls, ok, bad, drop, avg = m.groups()
                calls, ok, bad, drop, avg = map(int, (calls, ok, bad, drop, avg))
                towers.append({"name": name, "total": calls, "success": ok, "failed": bad, "dropped": drop, "avgDuration": avg})
                total += calls
                success += ok
                failed += bad
                dropped += drop
                duration_sum += avg * calls
            if not towers:
                self.send_error(500, "Could not parse Hadoop output.")
                return
            payload = {"total": total, "success": success, "failed": failed, "dropped": dropped,
                       "avgDuration": round(duration_sum / total, 2) if total else 0, "towers": towers}
            data = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)
            return
        return super().do_GET()

print("NetPulse dashboard server running at http://localhost:8000")
print("Keep this window open. Press Ctrl+C to stop.")
ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
