#include <Servo.h>

// Create a Servo object to control the ESC
Servo esc;
#define trigPin 5   // Pin for SR04 Trigger
#define echoPin 4   // Pin for SR04 Echo
#define motorPin1 14  // Motor pin 1 on L293D
#define motorPin2 12  // Motor pin 2 on L293D
#define motorPin3 13  // Motor pin 1 on L293D
#define motorPin4 15  // Motor pin 2 on L293D
int pwmPin = 16;
int speed = 1000;

void setup() {
  // Initialize Serial Monitor
  Serial.begin(9600);

  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(motorPin1, OUTPUT);
  pinMode(motorPin2, OUTPUT);
  pinMode(motorPin3, OUTPUT);
  pinMode(motorPin4, OUTPUT);
  esc.attach(pwmPin);

  esc.writeMicroseconds(speed);  // Arm the ESC
  delay(2000);
}

void loop() {
  long duration, distance;

  // Trigger the sensor
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // Read the echo and calculate distance
  duration = pulseIn(echoPin, HIGH);
  distance = duration * 0.034 / 2;

  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  if (distance > 0 && distance < 45) {
    // Stop the car
    stopCar();

    // Turn and move forward
    turnRight();
    delay(1000);
    moveForward();
  } else {
    // Move forward
    moveForward();
  }

  delay(100); // Short delay for stability
}

void stopCar() {
  digitalWrite(motorPin1, LOW);
  digitalWrite(motorPin2, LOW);
  digitalWrite(motorPin3, LOW);
  digitalWrite(motorPin4, LOW);
  esc.writeMicroseconds(1000);
  Serial.println("Car stopped");
}

void turnRight() {
  digitalWrite(motorPin1, LOW);
  digitalWrite(motorPin2, HIGH);
  digitalWrite(motorPin3, HIGH);
  digitalWrite(motorPin4, LOW);
  esc.writeMicroseconds(1000);
  Serial.println("Turning right");
}

void moveForward() {
  digitalWrite(motorPin1, LOW);
  digitalWrite(motorPin2, HIGH);
  digitalWrite(motorPin3, LOW);
  digitalWrite(motorPin4, HIGH);
  esc.writeMicroseconds(1100);
  Serial.println("Moving forward");
}

