# Project
DIY low-voltage mono electric-guitar amp; hardware coaching/commissioning, not an app. Goal: build and verify each stage, then play guitar through speaker/headphones.

## Architecture
1. Input protection + TL084CN U1B unity buffer (out pin 7)
2. U1C gain (~2–12x)
3. U1D asymmetric soft clipping
4. Passive 3-band FMV tone stack
5. U2A recovery (~8.5x)
6. Volume + Bright
7. U2B Presence
8. Master volume + U2C buffer
9. NE5532 mono-to-both-headphone-channels driver
10. TPA3116D2 module → 8 Ω guitar speaker
U1/U2: TL084CN. U1A buffers VREF; U2D unused/terminated. Planned external 19 V power supply; actual preamp +VPRE/VREF implementation unconfirmed. GND ≠ VREF. TPA speaker outputs are BTL: neither to GND.

## Working rules
- One stage and one practical checkpoint at a time; concise explanations, low cognitive load.
- Retain future-stage issues privately/in existing notes; surface only upon reaching that stage, unless directly needed for current safety/testing.
- Explain expected readings + measurement method; define DoD before testing. Mark complete only from reported evidence; separate estimates from measurements.
- Update `Diary.md` after meaningful work: Sri Lanka date, changes, measured results, unresolved items, resume point. Keep this file compact; put session history in diary.
- At session start, read latest diary entry; update the checkpoint below when state changes.

## Current checkpoint (2026-12-30)
**Reference divider/buffer perfboard COMPLETED and basic DC retest PASSED by user report:** after transfer, pin3(VMID)-GND **9.7 V DC**, pin1(VREF)-GND **9.7 V DC**. Transfer/retest complete. No solder-side inspection, dynamic/load/scope results supplied. Stage1/audio stages remain unbuilt/unvalidated; do not call full amp complete.
Tested prototype topology copied for transfer: two10 kΩ breadboard divider; midpointVMID -> pins3,5,10,12; feedback1–2,6–7,8–9,13–14; pin4 ->positive; pin11 ->GND;220 nF green2A224J across4/11 close to IC (220 nF/100 V/±5%, nonpolar). Actual perfboard resistor values/socket use not reconfirmed. VMID is divider junction; VREF pin1 output; GND separate. Temporary unused-section links change as audio stages built.
Stage1 INPUT->1 MΩ->circuit GND pulldown, separate33 kΩ to protected-input node, lower-clamp1N4148 banded cathode->protected-input node/unbanded anode->GND, upper-clamp1N4148 unbanded anode->protected-input node/banded cathode->positive supply feeding U1 pin4, separate220 nF coupling capacitor to new buffer-input breadboard row, and separate1 MΩ bias resistor from buffer-input row to bufferedVREF/U1 pin1 assembled by user report; no visual/resistance check supplied. INPUT confirmed guitar signal, not supply positive. Reference buffer on perfboard; input network on separate breadboard; interboard circuitGND linked by report. Last confirmed power unplugged. NEXT:100 pF nonpolar capacitor (101) across bias resistor, buffer-input row->VREF/pin1; not yet reported installed. Keep pin5 disconnected from new input for now; temporary pin5->VMID link needs removal before eventual audio-input connection. Keep IC bypass in place. ESP conditioner stays separate until ready for injection. Stage1 remains incomplete/unvalidated.
Adapter label19 V/3.42 A; historical measured19.39 V DC, white-inner positive/outer negative. Series diode unavailable/user chose temporary omission, no reverse protection. Bulk470 µF/35 V now available but not installed;100 Ω filter resistor available,100 nF absent,220 nF substituted for local bypass. Do not use16 V bulk across19.39 V. User handles terminations.
ESP32 temporary source nominal100 Hz, latest A-C1.63 V DC/0.27 V AC. Conditioner220 nF->33 kΩ->OUT with10 kΩ OUT->ESP GND; historic0 V DC/~0.06 V AC passed; later intermittent -40 to-60 mV DC/0.191 V AC then DC zero, no clear newer numeric AC. Waveform/frequency unverified. Kept separate from adapter; removed for final guitar test. MeterDT-9205A. Detailed history in Diary.md.
## File map / trust
- `Perfboard-Placement-Concept.png`: generated placement illustration only, NOT verified wiring or proof of fit. Reference divider beside U1 pins1–3 near input; U1A inside U1. TPA module separate. Prompt `diagrams/perfboard-placement-prompt.txt`. Actual board dimensions/holes unknown.
- `Guitar-Amp-Roadmap.png`, `Guitar-Amp-Roadmap.svg`: graphical ten-stage status snapshot in root, updated 2026-12-30; generator `diagrams/draw_roadmap.py`. Green measured prep checks only; Stage1 orange/current; Stage2–10 unfilled. No full audio stage complete.
- `Schematic Diagram.jpg`: overall diagram; NOT verified wiring authority. Drawing/text discrepancies exist; inspect current stage before building.
- `Steps.md`, `Input protection`: connection notes; cross-check against actual circuit.
- `TL084CN_Guitar_Amplifier_Build_Roadmap.md`: design/BOM background, not build evidence.
- `stage-test-log.csv`: provisional acceptance outlines/status; contains deferred stage discrepancies. Consult relevant row only as needed.
- `Diary.md`: dated work/results/resume history.
- `tests/audio/`: generated laptop sine/pluck WAVs + Python generator; digital levels uncalibrated physically. ESP32 replaced laptop audio for current testing.
- `Electronics in schematics.pdf`, `Items list (where to buy).md`, `3 - U1D drive.png`: supporting references.




