#!/usr/bin/env python3
"""Probe an RTNode transport node and print its status payload.

The RTNode firmware attaches a compact status payload (battery, voltage,
charge state, uptime, radio parameters) to the rnstransport.probe
path-response announce. This tool requests that path, captures the payload,
then sends the normal probe packet for RTT/hops/RSSI/SNR.

microReticulum has no Reticulum stamp support, so stamping/enforcement is
disabled on this client instance. Sideband must not be using the RNode while
this runs.
"""

import argparse
import json
import os
import sys
import threading
import time

import RNS

# Must be set before RNS.Reticulum() starts.
RNS.Transport.STAMPS_ENABLED = False
RNS.Transport.STAMPS_ENFORCED = False
RNS.Transport.LR_STAMPS_ENFORCED = False
RNS.Transport.STAMP_DESTINATIONS = False
RNS.Transport.STAMP_PRS = False

DEFAULT_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rnode-probe")
STATE_NAMES = {
    0: "unknown",
    1: "discharging",
    2: "charging",
    3: "charged",
}


def hhmmss(seconds):
    seconds = int(seconds)
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    if days:
        return f"{days}d {hours}h {minutes}m"
    if hours:
        return f"{hours}h {minutes}m"
    if minutes:
        return f"{minutes}m {secs}s"
    return f"{secs}s"


def parse_status(data):
    if data is None or len(data) < 16:
        return None
    if data[0] != 0x52 or data[1] != 0x01:
        return None
    status = {
        "battery_percent": data[2],
        "battery_mv": (data[3] << 8) | data[4],
        "battery_state": STATE_NAMES.get(data[5], "unknown"),
        "battery_installed": bool(data[6] & 0x01),
        "battery_ready": bool(data[6] & 0x02),
        "uptime_s": int.from_bytes(data[7:11], "big"),
        "sf": data[11],
        "cr": data[12],
        "bw_khz": (data[13] << 8) | data[14],
        "txpower": data[15],
    }
    if len(data) >= 20:
        status["frequency_hz"] = int.from_bytes(data[16:20], "big")
    return status


class ProbeAnnounceHandler:
    aspect_filter = "rnstransport.probe"
    receive_path_responses = True

    def __init__(self, target):
        self.target = target
        self.path_event = threading.Event()
        self.status_event = threading.Event()
        self.identity = None
        self.app_data = None
        self.is_path_response = False

    def received_announce(self, destination_hash, announced_identity, app_data,
                          announce_packet_hash=None, is_path_response=False):
        if destination_hash != self.target:
            return
        self.identity = announced_identity
        self.is_path_response = is_path_response
        self.path_event.set()
        if app_data:
            self.app_data = bytes(app_data)
            self.status_event.set()


def wait_for_rnode(timeout=30):
    deadline = time.time() + timeout
    while time.time() < deadline:
        online = [i for i in RNS.Transport.interfaces if getattr(i, "online", False)]
        if any("RNode" in str(i) for i in online):
            return True
        time.sleep(1)
    return False


def send_probes(destination_hash, identity, count, size, timeout):
    dest = RNS.Destination(
        identity, RNS.Destination.OUT, RNS.Destination.SINGLE,
        "rnstransport", "probe",
    )
    if dest.hash != destination_hash:
        print(f"ERROR: derived destination hash {dest.hash.hex()} does not match", file=sys.stderr)
        return None

    results = []
    for index in range(count):
        packet = RNS.Packet(dest, os.urandom(size))
        receipt = packet.send()
        started = time.time()
        while receipt.status == RNS.PacketReceipt.SENT and time.time() - started < timeout:
            time.sleep(0.1)

        if receipt.status != RNS.PacketReceipt.DELIVERED:
            results.append({"timeout": True})
            continue

        proof = receipt.proof_packet
        results.append({
            "timeout": False,
            "rtt": receipt.get_rtt(),
            "hops": RNS.Transport.hops_to(destination_hash),
            "rssi": getattr(proof, "rssi", None),
            "snr": getattr(proof, "snr", None),
        })
        if count > 1 and index + 1 < count:
            time.sleep(1)
    return results


def print_report(destination_hash, results, status):
    delivered = [r for r in results if not r["timeout"]]
    if not delivered:
        print(f"Probe {destination_hash.hex()}: no reply")
        return

    r = delivered[-1]
    rtt = r["rtt"]
    rtt_text = f"{rtt:.3f} s" if rtt >= 1 else f"{rtt * 1000:.0f} ms"
    line = f"Probe {destination_hash.hex()}: reply {rtt_text}, {r['hops']} hop(s)"
    if r["rssi"] is not None:
        line += f", RSSI {r['rssi']} dBm"
    if r["snr"] is not None:
        line += f", SNR {r['snr']} dB"
    print(line)

    if status is None:
        print("  status: not present (node firmware has no status payload, or the path response was missed)")
        return

    state = status["battery_state"]
    mv = status["battery_mv"]
    print(f"  battery: {status['battery_percent']}% ({mv / 1000:.2f} V, {state}), uptime {hhmmss(status['uptime_s'])}")
    radio = f"  radio: SF{status['sf']}, CR 4/{status['cr']}, BW {status['bw_khz']} kHz, {status['txpower']} dBm"
    if "frequency_hz" in status:
        radio += f", {status['frequency_hz'] / 1e6:.3f} MHz"
    print(radio)


def main():
    parser = argparse.ArgumentParser(description="Probe an RTNode and print its status payload")
    parser.add_argument("probe_hash", help="rnstransport.probe destination hash (32 hex chars)")
    parser.add_argument("--config", default=DEFAULT_CONFIG, help="Reticulum config directory (default: %(default)s)")
    parser.add_argument("-n", "--probes", type=int, default=1, help="number of probe packets (default: 1)")
    parser.add_argument("-s", "--size", type=int, default=16, help="probe payload size in bytes (default: 16)")
    parser.add_argument("-t", "--timeout", type=float, default=20.0, help="path/probe timeout in seconds (default: 20)")
    parser.add_argument("--json", action="store_true", help="print JSON")
    parser.add_argument("-v", "--verbose", action="count", default=0)
    args = parser.parse_args()

    try:
        probe_hash = bytes.fromhex(args.probe_hash)
        if len(probe_hash) != 16:
            raise ValueError
    except ValueError:
        print("ERROR: probe hash must be 32 hexadecimal characters", file=sys.stderr)
        return 1

    if not os.path.exists(args.config):
        print(f"ERROR: config not found: {args.config}", file=sys.stderr)
        return 1

    RNS.Reticulum(configdir=args.config, loglevel=3 + args.verbose)
    if not wait_for_rnode():
        print("ERROR: RNode interface did not come online. Is Sideband using it?", file=sys.stderr)
        return 1

    handler = ProbeAnnounceHandler(probe_hash)
    RNS.Transport.register_announce_handler(handler)

    # Force a path request even if a path is already known: the path
    # response is what carries the status payload.
    RNS.Transport.request_path(probe_hash)
    if not handler.path_event.wait(args.timeout):
        print("ERROR: no path response from the transport node", file=sys.stderr)
        return 2

    identity = handler.identity or RNS.Identity.recall(probe_hash)
    if identity is None:
        print("ERROR: could not recall the node identity", file=sys.stderr)
        return 2

    # The status may arrive with the path response. If not, continue with the
    # probe and report that the status payload is absent.
    handler.status_event.wait(2.0)
    status = parse_status(handler.app_data)

    results = send_probes(probe_hash, identity, args.probes, args.size, args.timeout)
    if results is None:
        return 2

    if args.json:
        print(json.dumps({
            "probe_hash": probe_hash.hex(),
            "probes": results,
            "status": status,
        }, indent=2))
    else:
        print_report(probe_hash, results, status)

    return 0 if any(not r["timeout"] for r in results) else 2


if __name__ == "__main__":
    sys.exit(main())
