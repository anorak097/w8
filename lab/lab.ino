#include <Servo.h>
const byte BTN = 2, LED = 8, SERVO_PIN = 3;
Servo servo;
bool last = HIGH;

void setup() {
  Serial.begin(115200);
  pinMode(BTN, INPUT_PULLUP);
  pinMode(LED, OUTPUT);
  servo.attach(SERVO_PIN);
  servo.write(0);                       // 關門
}

void loop() {
  bool now = digitalRead(BTN);
  if (last == HIGH && now == LOW) Serial.println("BTN");
  last = now;
  delay(30);                            // 去彈跳

  if (!Serial.available()) return;
  String s = Serial.readStringUntil('\n');
  if (s.startsWith("A")) {              // 開門,3 秒後關閉
    servo.write(constrain(s.substring(1).toInt(), 0, 180));
    delay(3000);
    servo.write(0);
  } else if (s == "N") {                // 拒絕:LED 閃兩下
    for (int i = 0; i < 2; i++) {
      digitalWrite(LED, HIGH);
      delay(200);
      digitalWrite(LED, LOW);
      delay(200);
    }
  }
}