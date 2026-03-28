"""
WheelTrack AIIMS — BLE Beacon Simulator
Generates fake beacon data for 450 wheelchairs across 7 AIIMS campus zones.
Each wheelchair emits: wheelchair_id, zone, rssi, status every 3 seconds.
"""

import random
import threading
import time
import json
import signal
import sys

# ── AIIMS Campus Zones ──────────────────────────────────────────────────────
ZONES = {
    "RAK_OPD":       {"name": "RAK OPD Block (Main OPD)",   "count": 120, "priority": "HIGH"},
    "MAIN_HOSPITAL": {"name": "Main Hospital / Ward Block",  "count": 100, "priority": "HIGH"},
    "JPNA_TRAUMA":   {"name": "JPNA Trauma Centre",          "count":  60, "priority": "CRITICAL"},
    "BRAIRCH":       {"name": "Cancer Hospital (BRAIRCH)",    "count":  50, "priority": "HIGH"},
    "CN_CENTRE":     {"name": "CN Centre (Cardio + Neuro)",   "count":  50, "priority": "MEDIUM"},
    "MOTHER_CHILD":  {"name": "Mother & Child Block",         "count":  40, "priority": "MEDIUM"},
    "RP_EYE":        {"name": "RP Eye Centre",                "count":  30, "priority": "LOW"},
}

# Wheelchair lifecycle states
STATUSES = ["AVAILABLE", "IN_USE", "NEEDS_CLEANING", "IDLE_LOST", "MAINTENANCE", "CONDEMNED"]
STATUS_WEIGHTS = [0.45, 0.30, 0.10, 0.07, 0.05, 0.03]

# ── Build initial fleet ─────────────────────────────────────────────────────
fleet = []
wc_id = 1
for zone_id, zone_info in ZONES.items():
    for _ in range(zone_info["count"]):
        wheelchair = {
            "wheelchair_id": f"WC-{wc_id:03d}",
            "zone": zone_id,
            "zone_name": zone_info["name"],
            "rssi": random.randint(-90, -30),
            "status": random.choices(STATUSES, weights=STATUS_WEIGHTS, k=1)[0],
            "usage_count": random.randint(0, 500),
        }
        fleet.append(wheelchair)
        wc_id += 1

print(f"[INIT] Fleet initialized: {len(fleet)} wheelchairs across {len(ZONES)} zones")


# ── Graceful shutdown ────────────────────────────────────────────────────────
shutdown_event = threading.Event()

def signal_handler(sig, frame):
    print("\n[SHUTDOWN] Stopping simulator...")
    shutdown_event.set()

signal.signal(signal.SIGINT, signal_handler)


import argparse
import urllib.request
import urllib.error

# ── Main ─────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="WheelTrack BLE Simulator")
    parser.add_argument("--dry-run", action="store_true", help="Print only, do not POST to backend")
    args = parser.parse_args()

    print("[START] WheelTrack BLE Simulator — AIIMS Delhi")
    print(f"[INFO]  Emitting beacon data every 3 seconds for {len(fleet)} wheelchairs")
    if args.dry_run:
        print("[INFO]  Running in DRY RUN mode (no POSTs)")
    print("[INFO]  Press Ctrl+C to stop\n")

    def simulate_beacons_with_post():
        """Periodically update and emit beacon data for a random subset of the fleet."""
        tick = 0
        while not shutdown_event.is_set():
            tick += 1
            sample_size = min(20, len(fleet))
            sample = random.sample(fleet, sample_size)

            print(f"\n── Beacon Tick {tick} ({time.strftime('%H:%M:%S')}) ──")
            for wc in sample:
                wc["rssi"] = max(-95, min(-25, wc["rssi"] + random.randint(-5, 5)))
                if random.random() < 0.05:
                    wc["status"] = random.choices(STATUSES, weights=STATUS_WEIGHTS, k=1)[0]

                payload = {
                    "wheelchair_id": wc["wheelchair_id"],
                    "zone": wc["zone"],
                    "rssi": wc["rssi"],
                    "status": wc["status"],
                    "timestamp": time.time(),
                }
                print(f"  📡 {json.dumps(payload)}")
                
                if not args.dry_run:
                    try:
                        req = urllib.request.Request(
                            "http://127.0.0.1:8000/beacon/update",
                            data=json.dumps(payload).encode("utf-8"),
                            headers={"Content-Type": "application/json"}
                        )
                        urllib.request.urlopen(req, timeout=1)
                    except Exception as e:
                        print(f"  ❌ Failed to POST: {e}")

            shutdown_event.wait(timeout=3)

    beacon_thread = threading.Thread(target=simulate_beacons_with_post, daemon=True)
    beacon_thread.start()

    # Keep main thread alive until shutdown
    try:
        while not shutdown_event.is_set():
            shutdown_event.wait(timeout=1)
    except KeyboardInterrupt:
        shutdown_event.set()

    print("[DONE] Simulator stopped.")

