#!/usr/bin/env python3
"""Send JSON commands to the REAPER Codex bridge."""

from __future__ import annotations

import argparse
import json
import random
import sys
import tempfile
import time
import urllib.parse
import urllib.request


DEFAULT_BASE_URL = "http://127.0.0.1:8080"
BRIDGE_ACTION = "_RS311088e2c8239f4632c8408b58e5894a0f7447dd"
DEFAULT_FILE_THRESHOLD = 512


def request_text(url: str, timeout: float) -> str:
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def api_url(base_url: str, command: str) -> str:
    return base_url.rstrip("/") + "/_/" + command


def encode_path_part(value: str) -> str:
    return urllib.parse.quote(value, safe="")


def parse_extstate_response(text: str) -> str:
    for line in text.splitlines():
        parts = line.split("\t", 3)
        if len(parts) == 4 and parts[:3] == ["EXTSTATE", "Codex", "result"]:
            return parts[3]
    return text.strip()


def send_command(
    base_url: str,
    command: dict,
    timeout: float,
    poll_delay: float,
    file_threshold: int,
    transport: str,
) -> str:
    payload = json.dumps(command, separators=(",", ":"), ensure_ascii=True)
    if transport not in {"auto", "direct", "file"}:
        raise SystemExit("transport must be auto, direct, or file")
    use_file = transport == "file" or (transport == "auto" and len(payload) > file_threshold)
    if use_file:
        with tempfile.NamedTemporaryFile(
            "w",
            encoding="utf-8",
            prefix="codex_reaper_cmd_",
            suffix=".json",
            delete=False,
        ) as handle:
            handle.write(payload)
            command_file = handle.name
        payload = json.dumps({"cmd_file": command_file}, separators=(",", ":"), ensure_ascii=True)

    encoded_payload = encode_path_part(payload)
    batch = f"SET/EXTSTATE/Codex/cmd/{encoded_payload};{BRIDGE_ACTION}"
    request_text(api_url(base_url, batch), timeout=timeout)

    if poll_delay:
        time.sleep(poll_delay)

    result = request_text(api_url(base_url, "GET/EXTSTATE/Codex/result"), timeout=timeout)
    return parse_extstate_response(result)


def parse_command(args: argparse.Namespace) -> dict:
    if args.json:
        try:
            value = json.loads(args.json)
        except json.JSONDecodeError as exc:
            raise SystemExit(f"Invalid JSON: {exc}") from exc
        if not isinstance(value, dict):
            raise SystemExit("Command JSON must be an object")
        return value

    if args.cmd == "marker":
        return {"cmd": "marker", "text": args.text}
    if args.cmd == "cursor":
        return {"cmd": "cursor", "seconds": args.seconds}
    if args.cmd == "four-floor":
        return {
            "cmd": "four_floor",
            "track": args.track,
            "start_seconds": args.start,
            "beats": args.beats,
            "note": args.note,
            "velocity": args.velocity,
        }
    if args.cmd == "human-four-floor":
        rng = random.Random(args.seed)
        notes = []
        for beat in range(args.beats):
            notes.append(
                {
                    "beat": beat,
                    "delay_ms": rng.randint(args.min_delay_ms, args.max_delay_ms),
                    "dur_qn": args.duration,
                    "note": args.note,
                    "velocity": args.velocity,
                }
            )
        return {
            "cmd": "midi_notes",
            "track": args.track,
            "start_seconds": args.start,
            "beats": args.beats,
            "item_name": args.item_name,
            "notes": notes,
        }

    raise SystemExit("Provide --json or a subcommand")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument("--poll-delay", type=float, default=0.05)
    parser.add_argument("--json", help="Raw JSON command object to send")
    parser.add_argument(
        "--transport",
        choices=["auto", "direct", "file"],
        default="auto",
        help="How to send the command to REAPER. auto uses a temp file for larger payloads.",
    )
    parser.add_argument(
        "--file-threshold",
        type=int,
        default=DEFAULT_FILE_THRESHOLD,
        help="Payload byte threshold for auto file-backed transport.",
    )

    subparsers = parser.add_subparsers(dest="cmd")

    marker = subparsers.add_parser("marker")
    marker.add_argument("text")

    cursor = subparsers.add_parser("cursor")
    cursor.add_argument("seconds", type=float)

    four_floor = subparsers.add_parser("four-floor")
    four_floor.add_argument("--track", default="Kick")
    four_floor.add_argument("--start", type=float, default=0.0)
    four_floor.add_argument("--beats", type=int, default=4)
    four_floor.add_argument("--note", type=int, default=36)
    four_floor.add_argument("--velocity", type=int, default=110)

    human_four = subparsers.add_parser("human-four-floor")
    human_four.add_argument("--track", default="Drums MIDI")
    human_four.add_argument("--start", type=float, default=0.0)
    human_four.add_argument("--beats", type=int, default=4)
    human_four.add_argument("--note", type=int, default=36)
    human_four.add_argument("--velocity", type=int, default=112)
    human_four.add_argument("--duration", type=float, default=0.25)
    human_four.add_argument("--min-delay-ms", type=int, default=1)
    human_four.add_argument("--max-delay-ms", type=int, default=15)
    human_four.add_argument("--seed", type=int, default=14001)
    human_four.add_argument("--item-name", default="Codex humanized four-floor")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    command = parse_command(args)
    result = send_command(
        args.base_url,
        command,
        args.timeout,
        args.poll_delay,
        args.file_threshold,
        args.transport,
    )
    print(result)
    return 0 if result.startswith("ok:") else 1


if __name__ == "__main__":
    raise SystemExit(main())
