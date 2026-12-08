# Guitar amplifier build diary

Dates use Sri Lanka local time. Entries record completed work, reported measurements, and where to resume. A successful upload or voltage reading does not by itself mark an amplifier stage complete.

## 2026-12-08 — Signal conditioner parts confirmed

- User confirmed spare 33 kΩ, 10 kΩ and 220 nF non-polar components after schematic review.
- Proposed isolated test circuit: GPIO25 → 220 nF → 33 kΩ → OUT; 10 kΩ from OUT to ESP32 GND. Capacitor blocks DAC DC; resistors attenuate AC.
- Before wiring, unplug ESP32 USB; keep amplifier disconnected. After powering the source, measure OUT relative to ESP GND. Expected near 0 V DC after settling and approximately 0.06 V AC (estimate from prior 0.27 V AC source reading, nominal 100 Hz). Meter resolution/accuracy unconfirmed.
- Checkpoint: DC near zero and AC roughly 0.05–0.08 V; report readings for review. Low/zero AC reading requires checking meter range/resolution before concluding circuit failure.
- User subsequently reported assembled conditioner OUT relative to ESP GND: **0 V DC and 0.058 V AC**. This passes the source-conditioning multimeter checkpoint. Expected divider-only AC: 0.27 × 10/(33+10) ≈ 0.063 V; capacitor adds slight attenuation at nominal 100 Hz. Component tolerance and meter uncertainty remain; waveform/frequency not verified.
- All amplifier stages remain unvalidated. Keep ESP disconnected from amplifier; resume by confirming Stage 1 assembly, +VPRE and VREF before injection.

## 2026-12-06 — Stage 1 test-signal preparation

### Objective

Prepare a repeatable signal source for testing Stage 1: input protection and the U1B high-impedance buffer. Work through the amplifier one stage at a time, using measured acceptance criteria before marking each stage complete.

### What we did

- Reviewed Stage 1 in `Schematic Diagram.jpg` and the existing wiring notes. Its output test point is TL084CN U1B pin 7.
- Created laptop test audio in `tests/audio/`: a 1 kHz sine wave and simulated guitar plucks, plus `generate_signals.py` to regenerate them. These files have not been used to test the amplifier.
- Created `stage-test-log.csv` as a completion tracker. Its acceptance outlines are provisional; no amplifier stage has been marked complete.
- Discussed using one channel of a laptop headphone output as a signal source: signal to the 6.35 mm TS input tip, return to sleeve, and the unused headphone channel left disconnected.
- Chose an ESP32 as the temporary source because a suitable headphone cable was not available.
- Identified the board from its markings as an ESP32 DevKit V1. Selected Arduino IDE for this simple test.
- Provided a C++ sketch using the ESP32 DAC on GPIO25 / D25. It generates a nominal 100 Hz sine wave using 100 samples, centred on DAC code 128 with an amplitude of 32 codes.
- Resolved an upload interruption: Arduino IDE initially could not open COM9. The user subsequently confirmed that the sketch uploaded successfully; the exact fix and final port were not recorded.
- Measured GPIO25 relative to ESP32 GND with a multimeter while the ESP32 was powered over USB and disconnected from the amplifier.

### Reported measurements

| Test | Multimeter setting | Reading | Interpretation |
| --- | --- | --- | --- |
| GPIO25 to ESP32 GND | DC volts, 20 V range | 1.62 V DC | Average output level / waveform centre |
| GPIO25 to ESP32 GND | AC volts, 20 V range | 0.27 V AC | Consistent with the intended changing signal; accuracy depends on the meter |

The multimeter model and its AC specifications were not recorded. The AC reading is not a peak measurement. These readings are consistent with the intended sine wave but do not verify waveform shape, frequency, or distortion; no oscilloscope measurement was made.

### Concepts covered

- An analog waveform can ride on a DC offset. DC mode measures its average level; AC mode measures the changing component according to the meter's characteristics.
- The sketch's `128.0f + 32.0f * sinf(...)` expression sets both the centre and variation of the DAC codes. Code 128 is near half-scale; it does not command exactly 1.62 V. That voltage was measured on the actual board.
- Stage 1 should pass a small audio signal with nearly unchanged amplitude and polarity, while U1B's output is centred on VREF.
- VREF is approximately half the preamp supply only when the reference circuit establishes that value. A 4.5 V VREF was discussed as an example, not confirmed by measurement.

### State at the end of the session

- **Temporary signal source:** ESP32 programmed; DC and AC multimeter readings recorded.
- **Stage 1:** Not yet validated. No amplifier-stage test results were reported.
- **Connection:** ESP32 output remains disconnected from the amplifier. Its raw output still has a DC offset and needs conditioning before use at the input jack.
- **Available instrument:** Multimeter. No oscilloscope reported.
- **Not yet confirmed:** Preamp supply voltage, VREF implementation and measured value, current Stage 1 assembly, and resistor/capacitor stock for the signal-conditioning circuit.

### Resume here

1. Ask which resistors and capacitors are available for attenuating the ESP32 output and blocking its DC offset.
2. Define and assemble that small signal-conditioning circuit, then measure its output before connecting it to the amplifier.
3. Confirm Stage 1 wiring, power supply and VREF before testing signal transfer to U1B pin 7.

Keep guidance focused on the current stage. Retain findings about future stages until we reach them, unless they directly affect the current work's safety or testing. The final playing test will use the actual electric guitar and guitar cable.
