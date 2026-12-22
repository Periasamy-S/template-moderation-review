"""Merge overrides.json into the detailed CSV: manual_override, override_time, override_by, final_status."""
import csv, glob, json, os
ov = json.load(open("overrides.json", encoding="utf-8")) if os.path.exists("overrides.json") else {}
path = glob.glob("moderation_log_detailed_*.csv")[0]
rows = list(csv.DictReader(open(path, encoding="utf-8")))
extra = ["manual_override", "override_time", "override_by", "final_status"]
cols = [c for c in rows[0] if c not in extra] + extra
def final(status, d): return "APPROVED" if d == "approve" else "REJECTED" if d == "reject" else ("PENDING_MANUAL_REVIEW" if status == "MANUAL_REVIEW" else status)
for r in rows:
    o = ov.get(r["sno"], {}); d = o.get("decision", "")
    r["manual_override"], r["override_time"], r["override_by"], r["final_status"] = d, o.get("time", ""), o.get("by", ""), final(r["review_status"], d)
with open(path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
n = sum(1 for r in rows if r["manual_override"]); print(f"{path}: {len(rows)} rows, {n} overrides")
