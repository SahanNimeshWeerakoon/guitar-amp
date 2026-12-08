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

## Current checkpoint (2026-12-08)
Stage 1 NOT validated; all stages uncompleted. Temporary source is original ESP32 DevKit V1, USB-powered, Arduino IDE sketch uploaded. GPIO25 DAC generates nominal 100 Hz sine: 100 samples/period, 100 µs/sample, codes 128 ±32. User measured GPIO25→ESP GND: 1.62 V DC, 0.27 V AC. Multimeter only (model unknown); waveform/frequency not scope-verified. Sketch supplied in chat; no saved ESP32 sketch confirmed.
ESP remains disconnected from amp. Conditioner assembled: GPIO25 → 220 nF → 33 kΩ → OUT; 10 kΩ from OUT to ESP GND. User measured OUT→ESP GND: 0 V DC, 0.058 V AC; source-conditioning multimeter checkpoint passed. Waveform/frequency remain unverified. NEXT: confirm Stage 1 assembly, +VPRE and VREF before injection. Discussed 4.5 V VREF was hypothetical, not measured. Final test uses actual guitar/cable.

## File map / trust
- `Schematic Diagram.jpg`: overall diagram; NOT verified wiring authority. Drawing/text discrepancies exist; inspect current stage before building.
- `Steps.md`, `Input protection`: connection notes; cross-check against actual circuit.
- `TL084CN_Guitar_Amplifier_Build_Roadmap.md`: design/BOM background, not build evidence.
- `stage-test-log.csv`: provisional acceptance outlines/status; contains deferred stage discrepancies. Consult relevant row only as needed.
- `Diary.md`: dated work/results/resume history.
- `tests/audio/`: generated laptop sine/pluck WAVs + Python generator; digital levels uncalibrated physically. ESP32 replaced laptop audio for current testing.
- `Electronics in schematics.pdf`, `Items list (where to buy).md`, `3 - U1D drive.png`: supporting references.
