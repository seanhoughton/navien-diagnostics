# Navien diagnostics

Minimal passive serial capture appliance for a Waveshare ESP32-S3 7-inch touchscreen, with offline analysis on macOS.

## V0.1
- Capture incoming serial bytes without transmitting to the observed equipment.
- Show Wi-Fi status, IP address, byte count, elapsed time and recent hexadecimal bytes.
- Start, stop and clear capture locally.
- Preserve raw bytes in a bounded buffer; stop on capacity exhaustion.
- Export raw bytes and timestamp metadata over local HTTP.
- Analyze captures on the Mac; defer decoding, Home Assistant and persistent storage.

## Status
Initial specification and host utilities only. Firmware and board-specific display integration are not yet implemented or tested. Verify the exact Waveshare board revision and use a physically receive-only isolated interface before connecting to equipment. Test with a separate bench signal source first.

## Host workflow
`python3 tools/download.py http://navien-debug.local captures/session.bin`

`python3 tools/inspect.py captures/session.bin`

Expected firmware endpoints: GET /status (JSON), GET /capture.bin (raw bytes), GET /capture.csv (timestamp metadata). The download utility works once firmware implements the endpoint.

## References
- https://github.com/htumanyan/navien
- https://docs.waveshare.com/ESP32-S3-Touch-LCD-7
- https://docs.waveshare.com/ESP32-S3-Touch-LCD-7B

The older NCB-240 / KDC-330F protocol compatibility remains unverified.

## Resume development
Read [AGENTS.md](AGENTS.md), [hardware and diagnostic context](docs/hardware.md), [upstream protocol references](docs/protocol-references.md), and [V0.1 implementation plan](docs/v0.1.md) in that order. These documents are the handoff from initial research. No firmware has been built or flashed, no capture has been collected, and exact display SKU remains to be confirmed. Begin with the vendor example for the physical panel and a bench-tested passive receiver. The Python utilities are initial untested scaffolding.

## UI mockups

Editable SVG recreations of the original conversation concepts, sized for an 800×480 display. All displayed data and network addresses are illustrative.

### V0.1 — Minimal capture screen (implement first)

![Minimal capture screen](docs/mockups/capture-v0.1.svg)

### Future version — Bus analyzer

![Protocol analyzer screen](docs/mockups/bus-analyzer.svg)

The analyzer is a later milestone; do not implement its packet decoding, filtering or advanced controls as part of V0.1.

## Legacy protocol investigation
See [legacy Ready-Link research and capture playbook](docs/legacy-research.md) for original NCB manual references, NCB-H telemetry evidence, both frame families and silence troubleshooting.
