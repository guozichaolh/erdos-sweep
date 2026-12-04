"""Batch runner scaffold for Erdős sweep.
Reads batches/batch-1.md order, dispatches one problem at a time,
respects a daily cap (default 3/day to start), writes batches/tracker.md.

This does NOT call any LLM API itself — it is the queue + audit log.
Wire dispatch() to Jules / Antigravity in your environment.
"""
import re, pathlib, datetime

BATCH = pathlib.Path(__file__).parent.parent / "batches" / "batch-1.md"
TRACKER = pathlib.Path(__file__).parent.parent / "batches" / "tracker.md"
DAILY_CAP = 3

def dispatch(problem_id: int):
    # TODO: replace with Jules API / Antigravity CLI call.
    # e.g. subprocess.run(["jules", "run", "--prompt", open("skill/generator.md").read(), ...])
    print(f"[dispatch] Erdős #{problem_id} -> Generator (stub, wire to Jules here)")
    return "QUEUED"

if __name__ == "__main__":
    print(f"Erdős sweep — {datetime.date.today()} — cap {DAILY_CAP}/day")
    print("Order: #647, #128, #64, #19, #114, #7 first (see batches/batch-1.md)")
    for pid in [647, 128, 64]:
        dispatch(pid)
