"""Per-account transaction velocity and burst detection."""

from __future__ import annotations

from collections import defaultdict

def analyze(rows, threshold=5):
    counts = defaultdict(int)
    totals = defaultdict(float)
    for row in rows:
        account = str(row.get("account", row.get("from", "unknown")))
        counts[account] += 1
        totals[account] += abs(float(row.get("amount", 0)))
    result = [
        {"account": a, "count": c, "total": round(totals[a], 2), "burst": c >= threshold}
        for a, c in sorted(counts.items(), key=lambda kv: -kv[1])
    ]
    return {"summary": f"{sum(r['burst'] for r in result)} burst accounts", "accounts": result}
