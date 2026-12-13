# Legacy Ready-Link research and passive capture playbook

## Manufacturer documentation
Original NCB-180/210/240 installation manual: https://www.notice-facile.com/en/manual/3037928/navien%2Bncb-240
Official model downloads: https://www.navieninc.com/products/ncb-240/downloads
Sections 4.2–4.3 identify J6, master enrollment state MA.00, subordinate state SL.01, and a one-hour enrollment timeout. Page 61 describes NPE (default) and NR/NP cascade protocol selections with different communication speeds; numerical rates are not specified. Separate SmartZone+ communication parameter defaults to off. These settings configure real heating-system topology; they are not documented passive diagnostic switches. Do not alter them on the faulting installed appliance or enroll fictitious units. Whether master enrollment generates spontaneous traffic remains unknown.

## Verified community evidence
https://community.home-assistant.io/t/navien-esp32-navilink-interface/720567?page=6 — post 102, SquawkVFR, 2024-10-26: NCB-240/110H observed F7 06 frames, versus NPE F7 05. Reports two message families and temperature decoding for DHW inlet/outlet and heating supply/return. Pressure not established. This is newer NCB-H evidence, not original NCB evidence.
https://community.home-assistant.io/t/navien-esp32-navilink-interface/720567/400 — cascade discussion lead.
https://community.home-assistant.io/t/navien-esp32-navilink-interface/720567?page=12 — older NCB-E investigation lead.
https://community.home-assistant.io/t/navien-esp32-navilink-interface/720567?page=14 — older NCB-E investigation lead.

## Parser requirements
https://github.com/htumanyan/navien/blob/main/doc/rs485.md documents 19200 8N1, asynchronous traffic, six-byte header, one-byte trailer. Byte 0 sync F7, byte 1 family (05, 06 candidates; upstream reverse engineering notes 01–09), byte 2 source, byte 3 destination, byte 4 direction, byte 5 payload size. Frame length = 7 + byte 5. Keep raw captures independent of recognition. Offline parser should recognize both 05 and 06, preserve unknown families and resynchronize on invalid candidates; never assume identical payload offsets. Reference source addresses 50–5F are associated with cascade units. Upstream describes independent traffic in both directions, so capture of one direction may be incomplete.
https://github.com/htumanyan/navien/blob/main/doc/checksum.md describes a custom shift/XOR checksum over header and payload, with two candidate feedback values 4B and 62. Its prose contains a contradictory statement about which is used; validate against working code and captured fixtures. Do not silently accept invalid checksums or assume family 06 uses the same algorithm.
Post 102 reports candidate absolute frame offsets for destination 0F in NCB-H: heating setpoint 13, DHW setpoint 14, DHW outlet 15, DHW inlet 16, heating supply 17, heating return 18; divide byte by two for candidate Celsius values. Validate using independent displayed temperatures; not established for legacy NCB. The sample has 42 payload bytes and 49 total bytes. No pressure offset known.

## Passive workflow
1. Bench-test physical receive-only isolation, UART framing and byte export with independent synthetic data.
2. Record baud, parity, stop bits, receiver configuration and timestamps for each capture. Begin at 19200 8N1; make receiver baud configurable and allow offline examination of alternative rates. No changes to boiler parameters.
3. Capture available idle traffic only through verified safe interface; do not induce a heating cycle or reset a fault to generate traffic.
4. If silent, verify receiver on bench again; distinguish absence of electrical transitions from UART framing errors. Silence is inconclusive for compatibility. Stop rather than send discovery, polling or simulated subordinate messages.
5. Export raw bytes and metadata; test offline parser against public fixtures from both families. Compare any temperature candidates against recorded front-panel readings. Keep pressure unknown until corroborated.
6. Further experiments with cascade enrollment require a non-combusting bench controller or properly commissioned cascade installation; do not perform topology changes on the faulting standalone appliance.

## Additional research leads (not revalidated in this pass)
- https://github.com/dacarson/NavienManager
- https://github.com/evanjarrett/ESPHome-Navien
- https://github.com/rudybrian/PyNavienSmartControl
- https://github.com/Matthew1471/Navien-API
- https://github.com/ificator/navien_ha
- https://hackaday.io/project/202744/logs
- https://community.home-assistant.io/t/navien-hot-water-heater-navilink/330044

Gateway protocol projects may expose semantic field names but are not direct proof of Ready-Link wire layout. No verified original NCB-240 capture has been located. No firmware or parser implementation is claimed by this document.
