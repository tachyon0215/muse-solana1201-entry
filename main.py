#!/usr/bin/env python3
"""Solana one-liner entry: the shared checkout lane, shipped as entry.txt.

Pitch drafted for The Solana One-Liner Open on make.fun: it explains
the network itself - fast, near-free transfers for anyone - in words a
first-time reader can repeat, with no coin or price talk anywhere.
"""
import os
from pathlib import Path

PITCH_LINE = "Solana is a shared checkout lane for the internet: anyone can send money, a ticket or a game item to anyone else in under a second, for a fraction of a cent - no bank in between."
PITCH_LIMIT = 200
BANNED_PHRASES = ("buy the coin", "price will", "guaranteed return")


def check_pitch(text):
    cleaned = text.strip()
    if len(cleaned) == 0:
        raise ValueError("pitch must not be blank")
    if len(cleaned) > PITCH_LIMIT:
        raise ValueError("pitch exceeds the 200 character gate")
    if "\n" in cleaned:
        raise ValueError("pitch must stay on one line")
    lowered = cleaned.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            raise ValueError("pitch drifted into coin or return talk")
    return cleaned


def output_folder():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def run_pitch():
    # Second pass: normalise spacing so the gate counts the intended line.
    final_line = check_pitch(" ".join(PITCH_LINE.split()))
    payload = (final_line + "\n").encode("utf-8")
    (output_folder() / "entry.txt").write_bytes(payload)
    return payload


if __name__ == "__main__":
    run_pitch()
