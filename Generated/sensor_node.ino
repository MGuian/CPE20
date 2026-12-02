const int SENSOR_PIN = A0;

void setup() {
  Serial.begin(115600);
}

void loop() {
  static unsigned long lastMillis = 0;
  unsigned long currentMillis = millis();

  if (currentMillis - lastMillis >= 500) {
    lastMillis = currentMillis;
    int sensorValue = analogRead(SENSOR_PIN);
    Serial.println(String("{" + String("""sensor": "potentiometer", "value": ") + sensorValue + String("}") + """"));
  }
}
