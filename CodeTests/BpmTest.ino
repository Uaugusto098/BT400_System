/*
  Código simplificado: mostra o BPM no Serial Monitor do Arduino IDE
  usando a biblioteca PulseSensorPlayground
*/

#include <PulseSensorPlayground.h>

const int PULSE_INPUT = A0;         // Fio roxo (sinal) do PulseSensor na entrada analógica A0
const int PULSE_BLINK = LED_BUILTIN; // LED embutido pisca a cada batimento
const int THRESHOLD = 507;          // Ajuste este valor conforme o comportamento do seu sensor

PulseSensorPlayground pulseSensor;

void setup() {
  Serial.begin(9600);  // Baud rate padrão do Serial Monitor

  pulseSensor.analogInput(PULSE_INPUT);
  pulseSensor.blinkOnPulse(PULSE_BLINK);
  pulseSensor.setThreshold(THRESHOLD);

  if (pulseSensor.begin()) {
    Serial.println("Sensor iniciado com sucesso!");
  }
}

void loop() {
  if (pulseSensor.sawStartOfBeat()) {
    int myBPM = pulseSensor.getBeatsPerMinute();
    Serial.print("BPM: ");
    Serial.println(myBPM);
  }

  delay(20);
}