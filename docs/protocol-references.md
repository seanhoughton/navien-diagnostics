# Protocol research and upstream references

## Primary baseline
https://github.com/htumanyan/navien

This is the upstream reverse-engineered Navien serial protocol and ESPHome project. The NPE-240A is the extensively tested reference platform; do not assume original NCB-240 compatibility. Its hardware guide, protocol notes, checksum implementation, parser and recorded traces are the starting point for OFFLINE analysis.

Reference paths discussed during research (check current upstream tree and pin a commit before adopting code):
- https://github.com/htumanyan/navien/blob/main/hardware-guide.md
- https://github.com/htumanyan/navien/tree/main/esphome
- https://github.com/htumanyan/navien/blob/main/esphome/components/navien/navien_proto.h
- https://github.com/htumanyan/navien/blob/main/esphome/components/navien/navien_link.cpp
- https://github.com/htumanyan/navien/blob/main/doc/rs485.md
- https://github.com/htumanyan/navien/blob/main/doc/checksum.md
- https://github.com/htumanyan/navien/tree/main/trace/rs485

Secondary implementation: https://github.com/dacarson/NavienManager

Community discussion: https://community.home-assistant.io/t/navien-hot-water-heater-navilink/330044

Original NCB service manual: https://studylib.net/doc/18118154/service-manual---navien-ncb-combi

## Working protocol hypothesis (not validated against the installed unit)
Ready-Link is Navien's wired cascade communication system. NaviLink is the remote monitoring gateway/protocol used on supported equipment. Shared connector appearance and controller family suggest a possible shared electrical architecture but do not establish application protocol compatibility. The original installation predates some NaviLink support; controller replacement history is unknown.

The upstream reference framing discussed in research is 19200 baud, 8N1, binary messages with a six-byte header, variable payload and one-byte checksum. Candidate marker 0xF7; payload length reportedly at header offset 5; candidate total frame length 7 + payload length. Confirm field semantics and checksum against current upstream parser and recorded fixtures before treating these as facts. Do not copy or instantiate the upstream active controller; reuse only offline parsing/checksum logic after checking its license.

## Offline analysis approach
1. Preserve complete raw capture including unknown and malformed bytes.
2. Inspect candidate sync markers, frame lengths and timing.
3. Validate candidate framing using the upstream checksum and sample traces.
4. Preserve unknown message types; classify rather than discard.
5. Compare decoded measurements with independent observations before assigning units or semantics.
6. If no bytes are observed, distinguish idle bus from electrical or protocol incompatibility. Do not generate requests on the boiler bus.

Useful eventual telemetry: primary inlet/outlet temperatures, domestic inlet/outlet temperatures, pressure, flow, pump status, burner modulation and fault codes, where actually available. No fields have been decoded on this unit yet.
