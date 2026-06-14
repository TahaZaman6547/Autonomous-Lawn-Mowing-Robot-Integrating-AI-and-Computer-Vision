#define trigPin 12   // Pin for SR04 Trigger
#define echoPin 14   // Pin for SR04 Echo
#define motorPin1 5  // Motor pin 1 on L293D
#define motorPin2 4  // Motor pin 2 on L293D

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(motorPin1, OUTPUT);
  pinMode(motorPin2, OUTPUT);
  
  // Initialize Serial Monitor
  Serial.begin(9600);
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
  distance = duration * 0.034 / 2; // Calculate distance in cm
  
  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");

  // If distance is between 0 and 20 cm, stop the motor
  if (distance > 0 && distance < 20) {
    digitalWrite(motorPin1, LOW);
    digitalWrite(motorPin2, LOW);
    Serial.println("Motor stopped");
  } else {
    // Run motor forward if distance is greater than or equal to 20 cm
    digitalWrite(motorPin1, HIGH);
    digitalWrite(motorPin2, LOW);
    Serial.println("Motor running");
  }
  
  delay(100); // Short delay for stability
}
