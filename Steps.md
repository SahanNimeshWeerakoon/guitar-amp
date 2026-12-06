==================================
Input Protection
==================================
Guitar cable connects to the 6.35 mm mono TS female jack.
Sleeve of the mono TS jack connects to GND.
Tip of the mono TS jack connects to one side of a 1 MΩ resistor.
The other side of that 1 MΩ resistor connects to GND. This is the input pulldown resistor.
The Tip of the mono TS jack also connects to one side of a 33 kΩ resistor.
The other side of the 33 kΩ resistor becomes the protected input node.
The protected input node connects to the anode of a 1N4148 diode.
The cathode of that diode connects to +VPRE.
The protected input node also connects to the cathode of another 1N4148 diode.
The anode of that diode connects to GND.
The protected input node then connects to one side of a 220 nF film capacitor.
The other side of the 220 nF capacitor becomes the U1B input node.
The U1B input node connects to one side of a 1 MΩ resistor.
The other side of that 1 MΩ resistor connects to VREF.
The U1B input node connects to one side of a 100 pF capacitor.
The other side of that 100 pF capacitor connects to VREF.
The U1B input node connects to U1B non-inverting input, pin 5 of the TL084CN.
U1B output, pin 7, connects directly to U1B inverting input, pin 6. This makes U1B a voltage follower/buffer.
U1B output, pin 7, then becomes the signal that goes to the next stage, the U1C Gain stage.

==================================
High-impedance buffer
==================================
From the protected input node, the guitar signal passes through the 220 nF coupling capacitor.
The other side of the 220 nF capacitor becomes the U1B input node.
The U1B input node connects to one side of a 1 MΩ resistor.
The other side of that 1 MΩ resistor connects to VREF.
The U1B input node also connects to one side of a 100 pF capacitor.
The other side of the 100 pF capacitor connects to VREF.
The U1B input node connects to pin 5 of the TL084CN, which is U1B's non-inverting + input.
Pin 7 of the TL084CN, which is U1B's output, connects directly to pin 6, which is U1B's inverting − input.
That pin 7 output is the buffered guitar signal and connects to the next stage, the U1C Gain stage.
The 1N4148 connected toward +VPRE ends at +VPRE and does not continue into U1B.
The 1N4148 connected toward GND ends at GND and does not continue into U1B.

==================================
Gain
==================================
Pin 7 of U1B connects directly to pin 10 of the TL084CN, which is the non-inverting (+) input of U1C.
Pin 9 of the TL084CN, which is U1C's inverting (−) input, connects to one side of a 4.7 kΩ resistor.
The other side of that 4.7 kΩ resistor connects to VREF.
Pin 8 of the TL084CN, which is the output of U1C, connects to one side of another 4.7 kΩ resistor.
The other side of that 4.7 kΩ resistor connects to the 47 kΩ Gain potentiometer.
The other end/wiper arrangement of the 47 kΩ Gain potentiometer connects back to pin 9 of U1C.
This 4.7 kΩ + 47 kΩ feedback path controls how much U1C amplifies the guitar signal.
With the Gain pot at minimum, U1C gives approximately 2× gain.
With the Gain pot at maximum, U1C gives approximately 12× gain.
Pin 8 of U1C is the output of the Gain stage.
Pin 8 of U1C then connects to the input of the next stage: U1D Drive / soft-clipping stage.

==================================
U1D drive / soft clipping
==================================
Pin 8 of U1C, the Gain-stage output, connects directly to pin 12 of the TL084CN, which is U1D's non-inverting + input.
Pin 13 of the TL084CN, which is U1D's inverting − input, connects through a 4.7 kΩ resistor to VREF.
Pin 14 of the TL084CN, which is U1D's output, connects through a 10 kΩ resistor to the 100 kΩ Drive potentiometer.
The Drive potentiometer connects back to pin 13, creating U1D's adjustable feedback path.
Therefore, turning the Drive potentiometer changes the gain of U1D.
Pin 14 also connects to the anode of a 1N4148 diode.
The cathode of that 1N4148 connects to pin 13.
Pin 14 also connects to the cathode of another 1N4148 diode.
The anode of that second 1N4148 connects through a red LED back to pin 13, with the LED oriented so this branch conducts in the opposite signal direction.
Those two diode branches are therefore connected across the U1D feedback path and create the asymmetric soft clipping.
Pin 14 branches again as the Drive-stage output.
That Drive-stage output then connects through a coupling capacitor to the input of the next stage, the 3-band FMV tone stack.

==================================
3-band FMV tone stack
==================================
The 220 nF coupling capacitor from U1D pin 14 connects to the FMV input node.
The FMV input node branches into two paths.
One path goes through the 470 pF treble capacitor to lug 3 of the 250 kΩ Treble potentiometer.
The other path goes through the 33 kΩ resistor to the tone-stack slope node.
The slope node connects through a 22 nF capacitor to the node shared by lug 1 of the Treble potentiometer and the upper side of the 1 MΩ Bass potentiometer.
The Bass potentiometer is used as a variable resistor, so its wiper is connected to one of its outer lugs.
The lower side of the Bass potentiometer connects to lug 3 of the 50 kΩ Middle potentiometer.
The slope node also connects through the second 22 nF capacitor to the wiper, lug 2, of the Middle potentiometer.
Lug 1 of the Middle potentiometer connects to GND.
Lug 2, the wiper, of the Treble potentiometer is the output of the FMV tone stack.
That Treble-wiper output connects to the next stage, the U2A tone-stack recovery amplifier.

==================================
U2A tone-stack recovery amplifier
==================================
The output from the Treble potentiometer wiper (lug 2) connects to one side of a 220 nF coupling capacitor.
The other side of the 220 nF capacitor connects to pin 3 of U2, which is the non-inverting + input of U2A.
Pin 3 also connects through a 1 MΩ resistor to VREF, so the U2A input is biased around VREF.
Pin 2 of U2, which is U2A's inverting − input, connects to one side of a 10 kΩ resistor.
The other side of the 10 kΩ resistor connects to VREF.
Pin 1 of U2, which is U2A's output, connects through a 75 kΩ resistor back to pin 2.
The 75 kΩ feedback resistor + 10 kΩ resistor give U2A a gain of approximately 8.5×.
Pin 1 of U2 is therefore the recovered/boosted tone-stack signal output.
Pin 1 then connects through a 220 nF coupling capacitor to the next stage, Volume + Bright.

==================================
volume + bright
==================================
U2 pin 1, the output of the tone-stack recovery amplifier, connects through the 220 nF coupling capacitor to lug 3 of the 100 kΩ Volume potentiometer.
Lug 1 of the 100 kΩ Volume potentiometer connects to VREF.
Lug 2, the moving wiper of the Volume potentiometer, becomes the Volume-stage output.
A 680 pF capacitor connects between lug 3 and lug 2 of the Volume potentiometer.
The Bright SPST switch is placed in series with that 680 pF capacitor, so opening the switch disables the Bright effect and closing it enables it.
Volume lug 2 then connects to the next stage, the U2B Presence stage.

==================================
Presence
==================================
Lug 2 (wiper) of the 100 kΩ Volume potentiometer connects directly to U2 pin 5, which is the non-inverting + input of U2B.
U2 pin 7, which is U2B's output, connects to one side of a 4.7 kΩ resistor.
The other side of that 4.7 kΩ resistor connects to U2 pin 6, which is U2B's inverting − input.
U2 pin 6 also connects to one side of another 4.7 kΩ resistor.
The other side of that second 4.7 kΩ resistor connects to lug 1 of the 100 kΩ linear Presence potentiometer.
Lug 2, the wiper of the Presence potentiometer, connects directly to lug 3; this makes the Presence pot act as a variable resistor.
The connected lug 2 + lug 3 of the Presence potentiometer connects to one side of a 10 nF capacitor.
The other side of the 10 nF capacitor connects to VREF.
Wire the Presence pot so that turning it clockwise reduces its resistance; if the physical pot works backwards, swap lug 1 and lug 3.
At minimum Presence, the stage is almost flat, approximately +0.4 dB at high frequencies.
At maximum Presence, frequencies starting around 1.7 kHz become increasingly emphasized.
By roughly 3.4 kHz and above, maximum Presence approaches approximately +6 dB.
This gives the effect Marshall describes: increasing Presence adds bite, attack and cutting high-frequency content rather than simply acting as another Treble knob.
U2 pin 7 is the completed Presence-stage output.
U2 pin 7 then connects to the next stage, the Master Volume.

==================================
master volume
==================================
U2B pin 7, the output of the Presence stage, connects to one side of a 220 nF coupling capacitor.
The other side of the 220 nF capacitor connects to lug 3 of the 100 kΩ audio/log Master potentiometer.
Lug 1 of the Master potentiometer connects to VREF.
Lug 2, the moving wiper of the Master potentiometer, connects directly to U2 pin 10, which is the non-inverting + input of U2C.
U2 pin 8, which is U2C's output, connects directly to U2 pin 9, which is U2C's inverting − input.
This makes U2C a 1× voltage follower/buffer, so it does not increase gain but provides a strong low-impedance output.
U2 pin 8 is the completed Master buffer output.
U2 pin 8 then branches into two paths: one goes to the NE5532 headphone-driver stage, and the other goes to the TPA3116D2 power-amplifier input stage.

==================================
Headphone driver
==================================
U2 pin 8, the Master-buffer output, branches into two headphone-driver paths.
One branch connects directly to NE5532 pin 3, the non-inverting + input of channel A.
NE5532 pin 1, channel A output, connects directly back to pin 2, its inverting − input, making channel A a 1× buffer.
NE5532 pin 1 connects to the positive (+) side of a 470 µF electrolytic capacitor.
The negative side of that capacitor connects through a 100 Ω resistor to the TIP terminal of the stereo headphone jack, which drives the left headphone channel.
The second branch from U2 pin 8 connects directly to NE5532 pin 5, the non-inverting + input of channel B.
NE5532 pin 7, channel B output, connects directly back to pin 6, its inverting − input, making channel B another 1× buffer.
NE5532 pin 7 connects to the positive (+) side of another 470 µF electrolytic capacitor.
The negative side of that capacitor connects through another 100 Ω resistor to the RING terminal of the stereo headphone jack, which drives the right headphone channel.
The SLEEVE terminal of the headphone jack connects to the amplifier's common GND.
NE5532 pin 8 connects to +VPRE.
NE5532 pin 4 connects to GND.
Both headphone channels therefore receive the same mono guitar signal, so you hear the guitar in both left and right ears.
The 470 µF capacitors block the VREF DC voltage from reaching the headphones while allowing the guitar audio signal through.
The 100 Ω resistors limit headphone current and make the NE5532's load easier to drive.

==================================
TPA3116D2 power-amplifier input
==================================
U2 pin 8, the Master-buffer output, provides the signal for the power amplifier.
U2 pin 8 connects to one side of a 1 µF film coupling capacitor.
The other side of the 1 µF capacitor becomes the TPA3116D2 audio-input signal.
That signal connects to the module's audio input terminal, usually labeled something like IN, L-IN, or R-IN, depending on the exact board.
The TPA3116D2 module's audio GND/input GND connects to the amplifier's common GND.
The module's power + terminal connects to +19 V / +VPOWER.
The module's power − / GND terminal connects to the amplifier's common GND.
The TPA3116D2 then amplifies the small signal from U2C into a high-current signal capable of driving the speaker.
The selected amplifier channel's OUT+ connects to one speaker terminal.
The same channel's OUT− connects to the other speaker terminal.
Neither speaker terminal connects to GND, because the TPA3116D2 normally uses a bridge-tied output.
The speaker should be your 8 Ω, 8-inch guitar speaker rated at least 25–30 W.
After that, the signal chain is complete: Guitar → preamp → Master buffer → TPA3116D2 → speaker.
