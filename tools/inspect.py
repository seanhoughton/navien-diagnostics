#!/usr/bin/env python3
"""Print an offline hex dump of a captured binary stream."""
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    data = args.capture.read_bytes()
    print(f"{len(data)} bytes")
    for offset in range(0, len(data), 16):
        chunk = data[offset:offset+16]
        ascii_text = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        print(f"{offset:08x}  {chunk.hex(' '):47}  {ascii_text}")

if __name__ == "__main__":
    main()
