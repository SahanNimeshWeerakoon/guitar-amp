# Beginner Guitar Amplifier — Complete Build Roadmap

## Core design

This project builds a portable, low-voltage, solid-state guitar amplifier for:

- Blues
- Classic rock
- Warm clean tones
- Edge-of-breakup
- Moderate overdrive

The amplifier uses:

- **TL084CN quad JFET-input op-amps (DIP-14)** for the preamp stages
- **NE5532 (DIP-8)** for the headphone driver
- **TPA3116D2 Class-D amplifier module** for the speaker power amplifier
- **19 V regulated external DC adapter**
- **8-inch, 8 Ω guitar speaker**, preferably 25–30 W RMS or more
- **Perfboard** for the final permanent build
- A breadboard for learning and testing the low-power stages before permanent assembly

The full signal chain is:

```text
Guitar
  ↓
Input protection
  ↓
High-impedance buffer
  ↓
Gain
  ↓
Drive / soft clipping
  ↓
3-band FMV tone stack
  ↓
Tone-stack recovery amplifier
  ↓
Volume + Bright
  ↓
Presence
  ↓
Master Volume
  ↓
Master buffer
  ├────────→ Headphone driver → Headphones
  ↓
TPA3116D2
  ↓
8 Ω guitar speaker
```

---

# 1. Everything the student should have

Think of this as installing your computer, VS Code, runtime, Git, and database before building a software application.

## Essential tools

| Item                        | Recommendation                  | Why                                        |
| --------------------------- | ------------------------------- | ------------------------------------------ |
| Digital multimeter          | Auto-ranging if possible        | Measure voltage, resistance and continuity |
| Soldering iron              | ~40–60 W temperature controlled | Perfboard assembly                         |
| Electronics solder          | 0.5–0.8 mm                      | Making solder joints                       |
| Solder sucker / solder wick | Both useful                     | Correct mistakes                           |
| Side cutters                | Small electronics type          | Trim component leads                       |
| Wire stripper               | Small-gauge wire                | Prepare wires                              |
| Needle-nose pliers          | Small                           | Bend and hold components                   |
| Small screwdrivers          | Phillips + flat                 | Terminals, pots, enclosure                 |
| Tweezers                    | Optional                        | Small components                           |
| Helping hands / PCB holder  | Recommended                     | Easier soldering                           |
| Solderless breadboard       | 1 large or 2 medium             | Prototype stages                           |
| Breadboard jumper wires     | Male-to-male                    | Prototype wiring                           |
| Safety glasses              | Recommended                     | Cutting leads and soldering                |

## Very useful but not mandatory

| Item                         | Why                                                |
| ---------------------------- | -------------------------------------------------- |
| Oscilloscope                 | Lets you see gain, clipping, noise and oscillation |
| Signal generator             | Sends known test signals through stages            |
| Current-limited bench supply | Makes initial testing safer                        |
| Component tester             | Helps identify capacitors/transistors/components   |
| Magnifying lamp              | Inspect solder joints and bridges                  |

You can build the amplifier with a multimeter alone, but an inexpensive oscilloscope makes learning much easier because you can directly see what the circuit is doing.

---

# 2. Boards and prototyping materials

| Item                        |            Qty |
| --------------------------- | -------------: |
| Large solderless breadboard |              1 |
| Good-quality perfboard      |     2–3 pieces |
| DIP-14 IC sockets           |              3 |
| DIP-8 IC sockets            |              2 |
| Breadboard jumper kit       |              1 |
| Hook-up wire                | Several metres |

Use sockets for the TL084CN and NE5532 rather than soldering the ICs directly to perfboard.

---

# 3. Semiconductors

| Purpose                     | Component               | Qty to buy |
| --------------------------- | ----------------------- | ---------: |
| U1 preamp                   | TL084CN, DIP-14         |          2 |
| U2 preamp                   | TL084CN, DIP-14         |          2 |
| U3 headphone amplifier      | NE5532, DIP-8           |          2 |
| Power amplifier             | TPA3116D2 module        |          1 |
| Reverse-polarity protection | Suitable Schottky diode |          2 |
| Drive clipping              | 1N4148                  |         10 |
| Asymmetric clipping         | Red LED                 |          5 |
| Power indicator             | LED                     |          3 |

Only **two TL084CN ICs** are required for the final design, but buying spares is sensible.

### Planned TL084CN allocation

#### U1 — TL084CN

- U1A — VREF buffer
- U1B — Guitar input buffer
- U1C — Gain stage
- U1D — Drive stage

#### U2 — TL084CN

- U2A — Tone-stack recovery
- U2B — Presence stage
- U2C — Master/output buffer
- U2D — Unused section, correctly terminated

---

# 4. Resistors

Use mainly:

**1/4 W, 1% metal-film resistors**

Recommended stock:

|  Value | Suggested qty |
| -----: | ------------: |
|  100 Ω |            10 |
|   1 kΩ |            10 |
| 4.7 kΩ |            20 |
|  10 kΩ |            20 |
|  22 kΩ |            10 |
|  33 kΩ |            20 |
|  47 kΩ |            20 |
|  75 kΩ |            10 |
| 100 kΩ |            20 |
|   1 MΩ |            20 |

Useful spare values:

- 220 Ω
- 470 Ω
- 2.2 kΩ
- 220 kΩ
- 470 kΩ

---

# 5. Capacitors

## Film / ceramic capacitors

|       Value | Qty |
| ----------: | --: |
|      100 pF |   5 |
|      470 pF |   5 |
|      680 pF |   5 |
|      4.7 nF |   5 |
|       22 nF |  10 |
|      100 nF |  20 |
|      220 nF |  10 |
|   1 µF film |   5 |
| 2.2 µF film |   3 |

## Electrolytic capacitors

Use suitable voltage ratings, preferably **25–35 V minimum**, with **35 V preferred** around the 19 V supply.

|            Value | Qty |
| ---------------: | --: |
|           2.2 µF |   5 |
|           4.7 µF |  10 |
|            47 µF |   5 |
| 100 µF / 25–35 V |  10 |
| 220 µF / 25–35 V |   5 |
|    470 µF / 35 V |   5 |
|   2200 µF / 35 V |   2 |

Electrolytic capacitors are polarized. Film and most ceramic capacitors are not.

---

# 6. Potentiometers

Current design:

| Control  | Potentiometer    |
| -------- | ---------------- |
| Gain     | 47 kΩ audio/log  |
| Drive    | 100 kΩ audio/log |
| Bass     | 1 MΩ audio/log   |
| Middle   | 50 kΩ linear     |
| Treble   | 250 kΩ linear    |
| Volume   | 100 kΩ audio/log |
| Presence | 100 kΩ linear    |
| Master   | 100 kΩ audio/log |

You need **8 panel potentiometers** plus matching knobs.

---

# 7. Switches

| Purpose                | Type                |
| ---------------------- | ------------------- |
| Power                  | SPST panel switch   |
| Bright                 | SPST toggle switch  |
| Optional speaker mute  | SPST                |
| Spare/future functions | A few SPDT switches |

---

# 8. Connectors

| Purpose      | Connector                                 |
| ------------ | ----------------------------------------- |
| Guitar input | 6.35 mm mono TS jack                      |
| Headphones   | 6.35 mm stereo TRS switched jack          |
| DC power     | Panel DC barrel jack matching the adapter |
| Speaker      | Internal terminals / spade connectors     |

Do not buy the DC jack until the exact adapter plug size is confirmed.

---

# 9. Power equipment

## Adapter

Recommended:

**19 V DC regulated**

**3 A minimum recommended**

A good-quality 19 V laptop-style power supply is suitable if its plug matches the selected DC jack.

There must be **no exposed 230 V mains wiring inside the DIY amplifier**.

---

# 10. Speaker

Target specification:

- **8-inch guitar speaker**
- **8 Ω**
- **At least 25–30 W RMS**
- Preferably around **94 dB/W/m or better sensitivity**
- Guitar-oriented frequency response rather than a flat hi-fi woofer

Do not buy a normal hi-fi woofer just because it is 8 inches and 8 Ω.

---

# 11. Wire

| Wire                 | Use                            |
| -------------------- | ------------------------------ |
| 22–24 AWG solid      | Perfboard links                |
| 22 AWG stranded      | Pots and switches              |
| Shielded audio cable | Guitar input / sensitive audio |
| 18–20 AWG stranded   | Speaker wiring                 |
| 18–20 AWG stranded   | Main DC power                  |
| Heat-shrink tubing   | Insulation                     |

---

# 12. Mechanical parts

Eventually obtain:

- Electronics chassis
- Wooden speaker cabinet material
- Carry handle
- Rubber feet
- Speaker grille
- Standoffs
- Screws
- Nuts
- Washers
- Potentiometer knobs
- Cable ties
- Adhesive cable mounts

Do not build the cabinet before the electronics work correctly.

---

# Build roadmap

The amplifier will be approached like a software system made from individually testable modules.

```text
Design
  ↓
Power
  ↓
VREF
  ↓
Input Buffer
  ↓
Gain
  ↓
Drive
  ↓
FMV Tone Stack
  ↓
Tone Recovery
  ↓
Volume + Bright
  ↓
Presence
  ↓
Master
  ↓
Headphones
  ↓
Complete Preamp Test
  ↓
Power Amplifier
  ↓
Speaker
  ↓
Full Integration
  ↓
Perfboard
  ↓
Chassis
  ↓
Cabinet
  ↓
Completed Amplifier
```

---

==================================================================================================

# Stage 0 — Finalize the engineering design

==================================================================================================

## Items needed

- Computer
- Schematic/documentation
- Calculator
- Optional circuit simulation software

## What this stage does

This is equivalent to designing the software architecture before implementation.

We verify:

```text
Power
VREF
Input
Buffer
Gain
Drive
Tone Stack
Recovery
Volume
Presence
Master
Headphones
Power Amp
Speaker
```

## Steps

1. Finalize every resistor value.
2. Finalize every capacitor value.
3. Simulate the FMV tone stack.
4. Calculate maximum gain.
5. Calculate clipping thresholds.
6. Verify TL084CN operating headroom.
7. Verify headphone-driver current.
8. Verify TPA3116D2 input requirements.
9. Produce the final schematic.
10. Produce the final BOM.
11. Produce the expected-voltage table.

## Stage passes when

There are no unexplained connections or placeholder component values.

---

==================================================================================================

# Stage 1 — Build the electronics development environment

==================================================================================================
Software analogy:

> Get a computer → install VS Code → understand how to run a file.

## Items needed

- Multimeter
- Breadboard
- Jumper wires
- Resistors
- Wire cutters
- External DC adapter

## What this stage does

Teaches the basic tools needed to safely prototype and diagnose circuits.

## Steps

Learn these multimeter modes:

```text
Continuity
Resistance (Ω)
DC voltage
```

Practice measuring a known resistor.

Example:

```text
Component:
47 kΩ resistor

Multimeter:
Resistance mode

Black probe:
One resistor leg

Red probe:
Other resistor leg

Expected:
Approximately 47 kΩ
```

Then test the breadboard with continuity mode so you understand which holes are internally connected.

## Stage passes when

You understand:

- Breadboard rows
- Power rails
- Ground
- +19 V
- Resistance
- Continuity
- DC voltage

---

==================================================================================================

# Stage 2 — Create the power system

==================================================================================================
Software analogy:

> Create `index.html`, run it, and prove the environment works before building the application.

## Items needed

- 19 V adapter
- DC barrel jack
- Protection diode
- Bulk filtering capacitors
- Filtering resistor
- TL084CN / socket
- Breadboard

## What this stage does

Creates the electrical foundations:

```text
+VPOWER
GND
+VPRE
VREF
```

## Basic structure

```text
19 V adapter
     │
     ▼
Protection
     │
     ▼
Bulk filtering
     │
     ├────────── TPA3116 supply
     │
     ▼
Preamp filtering
     │
     ▼
+VPRE
```

Create the midpoint:

```text
+VPRE
 │
47k
 │
 ├──── VMID
 │
47k
 │
GND
```

VMID should be approximately half the supply voltage.

The first TL084CN amplifier section buffers VMID to create a stable:

```text
VREF ≈ half the preamp supply
```

## Test

Multimeter:

**DC voltage mode**

Black probe:

```text
GND
```

Red probe:

```text
VREF
```

Expected:

approximately half of +VPRE.

## Stage passes when

All supply rails are stable and correct.

---

==================================================================================================

# Stage 3 — Guitar input buffer

==================================================================================================
Software analogy:

> Create the first endpoint and prove the input reaches the application.

## Items needed

- TL084CN
- 1 MΩ resistor
- 33 kΩ resistor
- 100 pF capacitor
- Guitar jack
- Coupling/filtering components

## What it does

The passive guitar pickup produces a relatively weak signal and should not be heavily loaded.

The input therefore presents approximately:

**1 MΩ input impedance**

Concept:

```text
Guitar
   │
   ▼
1 MΩ high-impedance input
   │
   ▼
TL084CN buffer
```

## Simplified connection

```text
Guitar
 │
33k
 │
 ├──────── TL084CN non-inverting input
 │
1M
 │
VREF
```

The op-amp section works as a voltage follower:

```text
Output ───────── Inverting input
```

Approximate voltage gain:

**1×**

## Test

With no guitar signal, the buffer output should sit approximately at:

```text
VREF
```

Then connect a guitar and verify clean signal transfer.

## Stage passes when

The guitar signal passes cleanly without intentional distortion.

---

==================================================================================================

# Stage 4 — Gain stage

==================================================================================================
Software analogy:

> Process the incoming request data.

## Items needed

- TL084CN section
- Gain potentiometer
- Feedback resistors
- Coupling capacitor

## What it does

Raises the small guitar signal to a more useful level.

Example:

```text
100 mV
   ↓
Gain
   ↓
500 mV
```

Concept:

```text
Buffer
  │
  ▼
Coupling capacitor
  │
  ▼
TL084CN Gain stage
  │
  ▼
Stronger guitar signal
```

The target range is approximately:

```text
2× ───────────── 12×
```

## Test

1. Set Gain to minimum.
2. Play the guitar.
3. Confirm a clean signal.
4. Increase Gain gradually.
5. Confirm the signal increases smoothly.
6. Check for oscillation, excessive hiss or unexpected distortion.

## Stage passes when

Gain works smoothly from minimum to maximum.

---

==================================================================================================

# Stage 5 — Drive / overdrive

==================================================================================================
This is where the project starts behaving like a guitar amplifier rather than just a clean audio amplifier.

## Items needed

- TL084CN section
- Drive potentiometer
- 1N4148 diodes
- Red LED
- Feedback resistors/capacitors

## What it does

Creates intentional soft/asymmetric clipping.

Clean waveform:

```text
       /\
      /  \
_____/    \_____
```

Moderate clipping:

```text
      __
     /  \
____/    \____
```

Strong clipping:

```text
    ____
___/    \___
```

The clipping components limit the waveform in a controlled way.

## Steps

1. Build the TL084CN Drive gain section first.
2. Test it without the clipping diodes.
3. Verify that the stage amplifies cleanly.
4. Add the clipping network.
5. Increase Drive slowly.
6. Observe/listen to the onset of clipping.

## Desired behaviour

```text
Clean
↓
Edge of breakup
↓
Blues breakup
↓
Warm overdrive
↓
Classic-rock crunch
```

## Stage passes when

Drive transitions smoothly without turning into unusable harsh fuzz.

---

==================================================================================================

# Stage 6 — FMV tone stack

==================================================================================================
Software analogy:

> Add filtering/business rules.

## Items needed

- 33 kΩ resistor
- 470 pF capacitor
- 22 nF capacitors
- Bass potentiometer
- Middle potentiometer
- Treble potentiometer

## What it does

Creates the classic interactive passive Bass/Middle/Treble guitar tone shaping.

```text
          ┌── Bass
Signal ───┼── Middle ─── Output
          └── Treble
```

The tone stack is passive.

It shapes frequencies but also reduces signal level.

## Initial test settings

```text
Bass   = 5
Middle = 5
Treble = 5
```

Then test one control at a time.

### Bass

Should change the lower-frequency weight.

### Middle

Should change the body, presence and degree of mid scoop.

### Treble

Should change attack and brightness.

## Stage passes when

All three controls work predictably without silence or severe crackling.

---

==================================================================================================

# Stage 7 — Tone-stack recovery

==================================================================================================

## Items needed

- TL084CN section
- 75 kΩ resistor
- 10 kΩ resistor
- Coupling capacitor

## What it does

The passive FMV network loses signal.

Conceptually:

```text
1 V
 │
 FMV
 │
0.1–0.2 V
```

The TL084CN recovery stage boosts the level again:

```text
FMV
 │
 ▼
TL084CN recovery stage
≈ 8.5×
 │
 ▼
Healthy signal level
```

## Test

Compare the signal before the FMV network and after the recovery stage.

The output should again be strong while remaining clean when Drive is low.

## Stage passes when

The tone stack no longer leaves the amplifier severely attenuated.

---

==================================================================================================

# Stage 8 — Volume + Bright

==================================================================================================

## Items needed

- 100 kΩ audio Volume potentiometer
- 680 pF capacitor
- Bright switch

## What it does

Volume controls the channel/preamp output level.

The Bright capacitor allows some high frequencies to bypass part of the Volume attenuation.

Concept:

```text
            680 pF
        ┌────||────switch────┐
        │                    │
Signal ─┴── Volume pot ──────┴─ Output
```

At low Volume:

**Bright effect is relatively strong.**

At high Volume:

**Bright effect becomes smaller.**

## Test

1. Set Volume low.
2. Toggle Bright.
3. Listen for additional attack/high-frequency detail.
4. Increase Volume.
5. Verify that the difference becomes less pronounced.

## Stage passes when

Volume behaves smoothly and the Bright switch has the expected effect.

---

==================================================================================================

# Stage 9 — Presence

==================================================================================================

## Items needed

- TL084CN section
- Presence potentiometer
- RC frequency-shaping network

## What it does

Adds adjustable upper-mid/high-frequency emphasis.

This is:

**a preamp presence control**

rather than the traditional negative-feedback presence circuit used in some tube power amplifiers.

Conceptually:

```text
Frequency →

Bass        Mids        Presence region
____        _____          ______
    \______/     \________/
```

## Test

Play chords with some Drive.

Presence low:

```text
Smoother
Darker
Less forward
```

Presence high:

```text
More bite
More attack
More forward
```

## Stage passes when

Presence changes upper-frequency character without simply duplicating the Treble control.

---

==================================================================================================

# Stage 10 — Master Volume and output buffer

==================================================================================================

## Items needed

- 100 kΩ audio Master potentiometer
- TL084CN buffer section
- Coupling components

## What it does

Gain, Drive, FMV, Volume and Presence create the guitar tone.

Master controls how much of that completed preamp sound is sent to the power amplifier.

Example:

```text
Gain   = 8
Drive  = 7
Volume = 7

Master = 2
```

This allows overdriven preamp tones without maximum room volume.

## Test

Keep the other controls fixed.

Rotate Master from:

```text
0 → 10
```

The level should change smoothly while the basic tonal character remains similar.

## Stage passes when

Master provides smooth final level control.

---

==================================================================================================

# Stage 11 — Headphone amplifier

==================================================================================================

## Items needed

- NE5532
- Coupling capacitors
- 100 Ω output resistors
- 6.35 mm stereo headphone jack

## What it does

Headphones are not connected to the TPA3116 speaker output.

Instead:

```text
Master buffer
      │
      ├────────→ TPA3116
      │
      ▼
    NE5532
    /    \
 Left   Right
   │      │
   └─ Headphones
```

Both channels receive the mono guitar signal.

## Test

1. Keep Master low.
2. Use inexpensive/test headphones initially.
3. Connect headphones.
4. Slowly increase level.
5. Verify both channels work.
6. Verify there is no dangerous DC at the headphone output.

## Stage passes when

Headphones work cleanly and safely.

---

# Stage 12 — Test the entire preamp

At this stage:

```text
Guitar
 ↓
Buffer
 ↓
Gain
 ↓
Drive
 ↓
FMV
 ↓
Recovery
 ↓
Volume + Bright
 ↓
Presence
 ↓
Master
 ↓
Output buffer
```

The speaker power amplifier is still separate.

Software analogy:

> Test your backend/API independently before integrating everything.

## Test these modes

### Clean

Low Gain, low Drive.

### Edge of breakup

Moderate Gain.

### Blues

Moderate Gain + Drive.

### Classic rock

Higher Gain + Drive.

Also test:

- Bass
- Middle
- Treble
- Bright
- Presence
- Volume
- Master

## Stage passes when

The entire preamp works correctly as one system.

---

# Stage 13 — TPA3116D2 power amplifier

## Items needed

- TPA3116D2 module
- 19 V supply
- Suitable input cable
- Speaker wiring
- 8 Ω test/guitar speaker

## What it does

The preamp produces voltage but cannot directly deliver enough current to drive an 8 Ω loudspeaker.

The TPA3116D2 converts the low-power audio signal into sufficient speaker power.

```text
Master output
      │
      ▼
TPA3116D2
      │
   OUT+ OUT-
      │   │
      └Speaker┘
```

## Critical rule

The TPA3116D2 normally uses a bridge-tied speaker output.

Therefore:

**Do not connect either speaker terminal to circuit ground.**

## Initial test

Test the TPA3116 module independently with a safe, controlled audio source at low level before connecting the full preamp.

## Stage passes when

The module produces clean audio into the speaker.

---

# Stage 14 — Integrate preamp + power amplifier

Software analogy:

> Connect frontend → API → backend → database and test the complete application.

The complete chain becomes:

```text
GUITAR
  ↓
INPUT
  ↓
BUFFER
  ↓
GAIN
  ↓
DRIVE
  ↓
FMV
  ↓
RECOVERY
  ↓
VOLUME
  ↓
BRIGHT
  ↓
PRESENCE
  ↓
MASTER
  ↓
TPA3116D2
  ↓
8" GUITAR SPEAKER
```

Parallel headphone path:

```text
MASTER
  ↓
NE5532
  ↓
HEADPHONES
```

## Initial settings

```text
Gain      = 2
Drive     = 0
Bass      = 5
Middle    = 5
Treble    = 5
Volume    = 2
Presence  = 3
Master    = 0
```

Then slowly increase Master.

## Stage passes when

The complete amplifier produces clean guitar sound without excessive:

- Hum
- Buzz
- Hiss
- Oscillation
- Switching noise

---

# Stage 15 — Transfer the proven circuit to perfboard

Software analogy:

> The prototype works. Refactor and deploy it properly.

Do not copy the breadboard physically without planning.

Create clear zones:

```text
┌───────────────────────────────────────┐
│ INPUT                                 │
│ BUFFER                                │
│ GAIN                                  │
│ DRIVE                                 │
│ FMV                                   │
│ RECOVERY                              │
│ VOLUME                                │
│ PRESENCE                              │
│ MASTER                                │
│ HEADPHONE                             │
└───────────────────────────────────────┘
```

Keep the TPA3116D2 physically separated from the sensitive preamp.

## Transfer order

```text
Power
TEST

VREF
TEST

Buffer
TEST

Gain
TEST

Drive
TEST

FMV
TEST

Recovery
TEST

Volume/Bright
TEST

Presence
TEST

Master
TEST

Headphones
TEST
```

## Stage passes when

The perfboard version behaves like the tested prototype.

---

# Stage 16 — Front-panel wiring

Install:

- Input
- Gain
- Drive
- Bass
- Middle
- Treble
- Volume
- Presence
- Bright
- Master
- Headphones
- Power switch

Use shielded cable for particularly sensitive low-level audio wiring.

Keep the guitar input wiring far from:

- Speaker wires
- TPA3116D2
- DC input wiring
- High-current power wiring

## Stage passes when

Every control operates correctly without adding significant noise.

---

# Stage 17 — Grounding and noise cleanup

Software analogy:

> Performance/security hardening before production.

Conceptual grounding:

```text
                 STAR POINT
                    ●
              _____/|\_____
             /      |      \
        PREAMP    POWER    INPUT
         GND       GND      GND
```

Avoid letting high speaker/power currents flow through the sensitive input-ground path.

## Test

No guitar connected.

Set:

- Gain relatively high
- Master moderate

Listen for:

- 50 Hz hum
- Buzz
- Hiss
- RF noise
- Oscillation
- Class-D switching interference

Fix the source rather than masking the symptom.

---

# Stage 18 — Electronics chassis

Only start chassis installation after the electronics work.

A sensible physical arrangement is:

```text
FRONT

INPUT                         MASTER
 │                               │
 ↓                               ↓

PREAMP ----------------------- OUTPUT


BACK

DC IN              TPA3116D2
                       │
                       ▼
                    SPEAKER
```

Important rule:

```text
INPUT  ← keep physically separated →  POWER AMP
```

---

# Stage 19 — Speaker cabinet

Only begin woodworking after the complete amplifier electronics are verified.

For blues and classic-rock use, an:

**8-inch open-back or partially open-back combo cabinet**

is a sensible starting point.

The cabinet eventually contains:

- 8-inch guitar speaker
- Electronics chassis
- Front controls
- Handle
- Speaker grille
- Rubber feet
- Ventilation
- DC input

---

# Stage 20 — Final complete amplifier

The finished system becomes:

```text
┌─────────────────────────────────┐
│        GUITAR AMPLIFIER         │
│                                 │
│ INPUT                           │
│                                 │
│ Gain                            │
│ Drive                           │
│                                 │
│ Bass                            │
│ Middle                          │
│ Treble                          │
│                                 │
│ Volume                          │
│ Presence                        │
│ Bright                          │
│ Master                          │
│                                 │
│ Headphones                      │
│                                 │
│ ┌─────────────────────────────┐ │
│ │                             │ │
│ │        8" SPEAKER           │ │
│ │                             │ │
│ └─────────────────────────────┘ │
└─────────────────────────────────┘
```

---

# Software-engineer analogy

| Software development  | Guitar amplifier          |
| --------------------- | ------------------------- |
| Architecture          | Schematic                 |
| Development computer  | Electronics workbench     |
| VS Code               | Breadboard                |
| Runtime/environment   | Power supply              |
| Environment variables | Supply rails + VREF       |
| HTTP input            | Guitar input              |
| Controller            | Input buffer              |
| Business logic        | Gain + Drive              |
| Filtering             | FMV tone stack            |
| Middleware            | Recovery + Presence       |
| UI level controls     | Volume + Master           |
| API output            | Master buffer output      |
| Backend               | TPA3116D2                 |
| Final destination     | Speaker                   |
| Unit tests            | Multimeter measurements   |
| Debugger              | Oscilloscope              |
| Local development     | Breadboard                |
| Production deployment | Perfboard                 |
| Server chassis        | Amplifier chassis/cabinet |

---

# Final development sequence

```text
DESIGN
  ↓
TOOLS / WORKBENCH
  ↓
POWER
  ↓
VREF
  ↓
TL084CN INPUT BUFFER
  ↓
TL084CN GAIN
  ↓
TL084CN DRIVE
  ↓
FMV TONE STACK
  ↓
TL084CN RECOVERY
  ↓
VOLUME + BRIGHT
  ↓
TL084CN PRESENCE
  ↓
MASTER
  ↓
TL084CN MASTER BUFFER
  ↓
NE5532 HEADPHONE DRIVER
  ↓
FULL PREAMP TEST
  ↓
TPA3116D2
  ↓
8 Ω GUITAR SPEAKER
  ↓
FULL SYSTEM TEST
  ↓
PERFBOARD
  ↓
CHASSIS
  ↓
CABINET
  ↓
FINAL WORKING AMPLIFIER
```

---

# Important build rule

This document is the **project roadmap**, not an instruction to solder everything at once.

When actual physical construction begins, use this workflow:

```text
ONE PHYSICAL ACTION
        ↓
VERIFY
        ↓
MEASURE
        ↓
CONFIRM CORRECT
        ↓
NEXT PHYSICAL ACTION
```

Do not build an entire stage blindly and only test it afterward.

Every physical connection should eventually include:

- Component reference
- Component value
- Exact pin / node
- Orientation
- Why it is used
- Common mistake
- Multimeter verification
- Expected result

This keeps the amplifier debuggable from the first wire to the final speaker test.
