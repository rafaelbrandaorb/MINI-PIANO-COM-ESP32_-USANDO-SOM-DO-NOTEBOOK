const int KEYS[] = {4, 16, 17, 18, 19, 21};
const int FREQS[] = {262, 294, 330, 349, 392, 440};  // Do, Re, Mi, Fa, Sol, La
const char* NAMES[] = {"Do", "Re", "Mi", "Fa", "Sol", "La"};
const int NUM_KEYS = sizeof(KEYS) / sizeof(KEYS[0]);

int playing = -1;

void setup() {
  Serial.begin(115200);
  for (int i = 0; i < NUM_KEYS; i++) {
    pinMode(KEYS[i], INPUT_PULLUP);
  }
}

void loop() {
  int pressed = -1;
  for (int i = 0; i < NUM_KEYS; i++) {
    if (digitalRead(KEYS[i]) == LOW) {
      pressed = i;
      break;
    }
  }

  if (pressed != playing) {
    playing = pressed;
    if (playing >= 0) {
      Serial.print("NOTE:");
      Serial.println(FREQS[playing]);
    } else {
      Serial.println("STOP");
    }
  }
  delay(5);
}
