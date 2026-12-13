# Coding agent instructions
Keep V0.1 small. Confirm exact board revision and use vendor display examples. Separate board adaptation, capture, HTTP export and UI. Use bounded buffers, preserve malformed bytes, avoid per-byte heap allocations, timestamp batches and document timing granularity. Report overflow and UART errors. Take consistent snapshots for export.
Passive diagnostics only: no serial transmission, polling, remote reset, firmware programming or actuator control. Use a physically receive-only isolated interface, verified on a bench source. Do not assume older boiler ports are compatible.
Keep credentials and actual captures outside git. Test host tools with synthetic fixtures. Document build and hardware verification separately from assumptions.

## Session handoff
Read docs/hardware.md, docs/protocol-references.md and docs/v0.1.md before implementation. The primary upstream is htumanyan/navien; use its offline parser and trace fixtures as references after verifying the source revision and license. The specific Waveshare 7-inch board variant is unconfirmed; resolve it before choosing pins or a build configuration. Keep the first milestone raw capture and HTTP download; do not expand into a full decoder or Home Assistant integration until captures exist. Record test evidence and remaining unknowns as work proceeds.

Read docs/legacy-research.md. Make receiver baud configurable; offline parsing must recognize F7 05 and F7 06 candidate families without assuming shared payload layouts. Preserve unknown frames and validate checksums against fixtures. No topology changes or active appliance messages.
