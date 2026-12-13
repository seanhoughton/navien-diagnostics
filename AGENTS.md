# Coding agent instructions
Keep V0.1 small. Confirm exact board revision and use vendor display examples. Separate board adaptation, capture, HTTP export and UI. Use bounded buffers, preserve malformed bytes, avoid per-byte heap allocations, timestamp batches and document timing granularity. Report overflow and UART errors. Take consistent snapshots for export.
Passive diagnostics only: no serial transmission, polling, remote reset, firmware programming or actuator control. Use a physically receive-only isolated interface, verified on a bench source. Do not assume older boiler ports are compatible.
Keep credentials and actual captures outside git. Test host tools with synthetic fixtures. Document build and hardware verification separately from assumptions.
