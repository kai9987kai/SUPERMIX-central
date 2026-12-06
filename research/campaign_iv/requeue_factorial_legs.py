"""Return failed factorial legs that were refused for lack of daily budget (never started) to the queue.
Run after local midnight so the new day's factorial share is available. Touches only c4_fact_* rows whose last
limitation says 'leg not started'; legs that trained and failed are left alone for investigation."""
import json, sqlite3, time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(r"C:\Users\kai99\Desktop\kjk")
db = sqlite3.connect(ROOT / "data/nexus.db")
done = []
for eid, p in db.execute("select experiment_id,payload from experiments where status in ('failed','deferred') and experiment_id like 'c4_fact_%'").fetchall():
    d = json.loads(p)
    last = d.get("known_limitations", [])[-1:]
    if not any("leg not started" in x or "Deferred due to resource" in x or ("Selective acquisition failed" in x and ("resolve host" in x or "unable to access" in x)) for x in last):
        continue
    d["status"] = "queued"
    d["start_timestamp"] = datetime.now(timezone.utc).isoformat()
    d["known_limitations"].append(f"Re-queued {time.strftime('%Y-%m-%dT%H:%M')} for the new day's factorial share.")
    db.execute("update experiments set status='queued', payload=? where experiment_id=?", (json.dumps(d), eid))
    done.append(eid)
db.commit()
with open(ROOT / "data/worker_restarts.jsonl", "a", encoding="utf-8") as f:
    f.write(json.dumps({"time": datetime.now(timezone.utc).isoformat(), "event": "factorial_legs_requeued", "detail": done}) + "\n")
print(done)
