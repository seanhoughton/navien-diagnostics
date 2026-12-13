#!/usr/bin/env python3
"""Download a raw capture from the local capture appliance."""
import argparse
from pathlib import Path
from urllib.request import urlopen

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base_url")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with urlopen(args.base_url.rstrip("/") + "/capture.bin", timeout=30) as response:
        data = response.read()
    args.output.write_bytes(data)
    print(f"Saved {len(data)} bytes to {args.output}")

if __name__ == "__main__":
    main()
