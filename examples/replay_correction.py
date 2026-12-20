"""Save two events and verify that a fresh interpreter can read the correction."""

import subprocess
import sys
import tempfile
from pathlib import Path

from mirrordna import Timeline


def replay(path):
    log = Timeline.load_from_file(path)
    records = log.get_events(actor="organiser")
    changes = [(entry.event_type, entry.payload["guests"]) for entry in records]
    if changes != [("plan", 60), ("correction", 40)]:
        raise ValueError(f"Unexpected history: {changes!r}")
    current = log.get_events(event_type="correction", actor="organiser")[-1]
    print("Fresh process recovered both records.")
    print("Current headcount from the correction:", current.payload["guests"])


def main():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "workshop.json"
        log = Timeline("workshop")
        log.append_event("plan", "organiser", {"guests": 60})
        log.append_event("correction", "organiser", {"guests": 40})
        log.save_to_file(path)
        print("First process saved a plan for 60 and a correction to 40.", flush=True)
        subprocess.run([sys.executable, __file__, "--read", str(path)], check=True)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--read":
        replay(sys.argv[2])
    elif len(sys.argv) == 1:
        main()
    else:
        raise SystemExit("Run without arguments to create a temporary timeline.")
