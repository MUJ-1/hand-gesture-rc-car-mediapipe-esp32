#include <BluetoothSerial.h>

BluetoothSerial SerialBT;

// Motor A pins (Left Motor usually)
#define IN1 12
#define IN2 14
#define ENA 13

// Motor B pins (Right Motor usually)
#define IN3 27
#define IN4 26
#define ENB 25

// Potentiometer pin
#define POT_PIN 34

int motorSpeed = 0;   // PWM speed (0–255)

void setup() {
  Serial.begin(115200);
  SerialBT.begin("ESP32_Car");

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(ENA, OUTPUT);

  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  pinMode(ENB, OUTPUT);

  pinMode(POT_PIN, INPUT);

  stopMotors();
}

void loop() {

  // Read potentiometer and map speed
  int potValue = analogRead(POT_PIN);          // 0–4095
  motorSpeed = map(potValue, 0, 4095, 0, 255); // 0–255

  // Optional: Add a minimum speed threshold to prevent stalling at very low pwm
  if (motorSpeed < 70) motorSpeed = 0; 

  if (SerialBT.available()) {
    char command = SerialBT.read();
    Serial.println(command);

    switch (command) {
      case 'F': forward(); break;
      case 'B': backward(); break;
      
      // New Soft Turns (Forward motion with one wheel slower)
      case 'L': turnLeft(); break;
      case 'R': turnRight(); break;
      
      // Renamed Rolling Turns (Spin in place at full speed)
      // NOTE: Configure your App buttons to send 'Q' and 'E' for these, 
      // or change these letters to match your app.
      case 'A': rollingLeft(); break;   
      case 'C': rollingRight(); break;
      
      case 'S': stopMotors(); break;
    }
  }
}

void forward() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  analogWrite(ENA, motorSpeed);
  analogWrite(ENB, motorSpeed);
}

void backward() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
  analogWrite(ENA, motorSpeed);
  analogWrite(ENB, motorSpeed);
}

// --- NEW FUNCTIONS ---

// Smooth Left Turn: Both motors forward, Left motor at half speed
void turnLeft() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  
  analogWrite(ENA, motorSpeed / 2); // Slow down left motor
  analogWrite(ENB, motorSpeed);     // Full speed right motor
}

// Smooth Right Turn: Both motors forward, Right motor at half speed
void turnRight() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  
  analogWrite(ENA, motorSpeed);     // Full speed left motor
  analogWrite(ENB, motorSpeed / 2); // Slow down right motor
}

// --- MODIFIED FUNCTIONS ---

// Rolling Left: Spin in place (Left Back, Right Fwd) at FULL speed
void rollingLeft() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  
  analogWrite(ENA, motorSpeed); // Changed to Full Speed
  analogWrite(ENB, motorSpeed); // Changed to Full Speed
}

// Rolling Right: Spin in place (Left Fwd, Right Back) at FULL speed
void rollingRight() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
  
  analogWrite(ENA, motorSpeed); // Changed to Full Speed
  analogWrite(ENB, motorSpeed); // Changed to Full Speed
}

void stopMotors() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
  analogWrite(ENA, 0);
  analogWrite(ENB, 0);
}