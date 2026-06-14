// Define the Arduino pins connected to the L293D
const int motorPin1 = 2; // IN1
const int motorPin2 = 3; // IN2
const int enablePin = 9; // EN (PWM pin)

void setup() {
  // Set motor control pins as outputs
  pinMode(motorPin1, OUTPUT);
  pinMode(motorPin2, OUTPUT);
  pinMode(enablePin, OUTPUT);
}

void loop() {
  // Gradually increase speed in the forward direction
  digitalWrite(motorPin1, HIGH);
  digitalWrite(motorPin2, LOW);
  
  for (int speed = 0; speed <= 255; speed += 5) {
    analogWrite(enablePin, speed); // Set motor speed
    delay(30); // Adjust delay to control acceleration speed
  }

  // Gradually decrease speed in the forward direction
  for (int speed = 255; speed >= 0; speed -= 5) {
    analogWrite(enablePin, speed);
    delay(30);
  }
  
  delay(1000); // Pause before changing direction

  // Gradually increase speed in the reverse direction
  digitalWrite(motorPin1, LOW);
  digitalWrite(motorPin2, HIGH);
  
  for (int speed = 0; speed <= 255; speed += 5) {
    analogWrite(enablePin, speed);
    delay(30);
  }

  // Gradually decrease speed in the reverse direction
  for (int speed = 255; speed >= 0; speed -= 5) {
    analogWrite(enablePin, speed);
    delay(30);
  }

  delay(1000); // Pause before repeating
}
