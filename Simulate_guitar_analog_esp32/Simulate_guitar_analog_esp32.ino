#include <Arduino.h>
#include <math.h>

constexpr uint8_t DAC_PIN = 25;   // GPIO25, often labelled D25
constexpr unsigned SAMPLES = 100;
constexpr uint32_t INTERVAL_US = 100; // 100 Hz sine wave

uint8_t sineTable[SAMPLES];
unsigned sampleIndex = 0;
uint32_t nextSample;

void setup() {
  for (unsigned i = 0; i < SAMPLES; ++i) {
    sineTable[i] = (uint8_t)lroundf(
      128.0f + 32.0f * sinf(2.0f * PI * i / SAMPLES)
    );
  }

  dacWrite(DAC_PIN, 128);
  nextSample = micros() + INTERVAL_US;
}

void loop() {
  if ((int32_t)(micros() - nextSample) >= 0) {
    dacWrite(DAC_PIN, sineTable[sampleIndex]);
    sampleIndex = (sampleIndex + 1) % SAMPLES;
    nextSample += INTERVAL_US;
  }
}