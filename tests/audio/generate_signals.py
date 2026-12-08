"""Generate repeatable, uncalibrated laptop audio test signals (standard library only)."""
from pathlib import Path
import math
import struct
import wave

RATE = 48000
DURATION = 12
PEAK = 0.1  # -20 dBFS sample peak; does not specify physical jack voltage
ROOT = Path(__file__).resolve().parent


def write_signal(name, samples):
    peak = max(abs(x) for x in samples)
    scale = PEAK / peak
    with wave.open(str(ROOT / name), "wb") as output:
        output.setnchannels(2)
        output.setsampwidth(2)
        output.setframerate(RATE)
        output.writeframes(b"".join(
            struct.pack("<hh", round(x * scale * 32767), round(x * scale * 32767))
            for x in samples
        ))


def main():
    times = [n / RATE for n in range(RATE * DURATION)]
    write_signal("01_1kHz_sine_minus20dBFS.wav", [
        math.sin(2 * math.pi * 1000 * t)
        * min(1, t / 0.02, (DURATION - t) / 0.02)
        for t in times
    ])
    # Low E, A and high E, four seconds per note. Harmonics decay faster
    # than the fundamental. This approximates the waveform, not pickup impedance.
    notes = (82.4069, 110.0, 329.6276)
    samples = []
    for t in times:
        local = t % 4.0
        frequency = notes[min(int(t // 4), 2)]
        attack = 1 - math.exp(-local / 0.002)
        release = min(1, (4.0 - local) / 0.02)
        value = sum(
            math.sin(2 * math.pi * frequency * harmonic * local)
            / harmonic * math.exp(-local * (0.8 + 0.35 * harmonic))
            for harmonic in range(1, 13)
        )
        samples.append(value * attack * release)
    write_signal("02_guitar_plucks_minus20dBFS.wav", samples)
    print("Created two 12-second stereo PCM WAV files; identical left/right channels.")
    print("Physical voltage must be calibrated at the amplifier input jack.")


if __name__ == "__main__":
    main()
