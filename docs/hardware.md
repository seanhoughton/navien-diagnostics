# Hardware and diagnostic context

## Boiler under investigation
- Manufacturer: Navien.
- Installed model: original NCB-240 combination condensing gas boiler (not NCB-240E or NCB-H).
- Functions: domestic hot water and closed-loop hydronic radiant floor heating.
- Original installation reportedly 2014; boiler/heat exchanger replacement reportedly 2019, according to service history relayed by a technician. Exact scope of that replacement and controller age are unknown.
- Front-panel controller marking observed in photographs: KDC-330F.
- Internal circulation pump marking: KDP-CT1W0725B, 120 VAC.
- Two five-position shrouded headers observed on the controller; lower marked J7, J5 unpopulated. J6 is identified in original installation documentation as the Ready-Link cascade communication interface. The upper connector label and exact electrical mapping remain unverified on this board.
- J9 is a separate factory programming header, not the accessory interface. Out of scope for this project.

## Failure history (reported and observed)
Recurring E001 overtemperature shutdown on domestic hot-water demand, initially during higher flow, later with a single shower and lukewarm outlet water. After draining/refilling the heating circuit and cleaning filters, the failure became much more frequent. Air was audible during circulation pump tests and subsequently escaped through the automatic vent. A complete purge was not established.
- Previous approximately one-hour vinegar flush produced blue solution.
- Domestic inlet filter and heating return strainer were substantially clear during inspection.
- Condensate trap had minor oily/silty residue; cleaned and O-ring replaced.
- Pump winding measured approximately 49 ohms; onboard pump test ran, with gurgling initially. Neither measurement established adequate hydraulic flow.
- Three-way valve actuator responded in both directions during onboard test; actual hydraulic position and flow unverified.
- Cold displayed temperatures A/B/C/D: 68/68/64/65 F.
- Static heating pressure after refill approximately 12.4–13.6 psi.
- Technician later reported pump pressure of 6 psi against a required 9 psi; measurement method and whether differential or static were not independently confirmed. Suspected corrosion and recommended pump/diverter repair and assessment/replacement of expansion tanks.
- Prior service history included multiple interventions. Root cause is not proven. Professional repair/replacement is separate from this diagnostic software project.

## Capture platform
- Existing hardware: Waveshare ESP32-S3 7-inch touchscreen, one of the ESP32-S3-Touch-LCD-7 family. Exact 7 versus 7B SKU and PCB revision must be checked on the physical device; do not guess.
- ESP32-S3 MCU, Wi-Fi, touchscreen, microSD capability. Vendor documentation for both variants describes onboard RS-485 hardware. Verify actual connector, transceiver, isolation and receive-only capability for the specific revision.
- Candidate display variants: 7 (800x480) and 7B (1024x600).
- Vendor documentation:
  - https://docs.waveshare.com/ESP32-S3-Touch-LCD-7
  - https://docs.waveshare.com/ESP32-S3-Touch-LCD-7B
- Existing display/dashboard work uses this hardware family. Reuse vendor display initialization examples; do not assume the existing dashboard firmware is available in this repository.
- No separate M5Stack or Raspberry Pi required for the intended capture architecture if a physically receive-only isolated interface can be established. Otherwise use suitable isolated receiver hardware.

## Constraints
Passive observation only, with no transmit or appliance-control path. Validate receive-only behavior on a separate bench signal source. Do not use the analyzer to operate a malfunctioning boiler or alter its safety protections. No actual household captures, credentials, contact details or network addresses in the public repository.
