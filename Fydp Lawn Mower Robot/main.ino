/*
lose sr04 wire
bldc stop when wheels run
*/

#include <ESP8266WiFi.h>
#include <WiFiClient.h> 
#include <ESP8266WebServer.h>
#include <Servo.h>

// Create a Servo object to control the ESC
Servo esc;

#define ENA   2           // Enable/speed motors Left-Right   GPIO(D2)
#define IN_1  14          // L298N in1 motors Rightx          GPIO(D5)
#define IN_2  12          // L298N in2 motors Right           GPIO(D6)
#define IN_3  13          // L298N in3 motors Left            GPIO(D7)
#define IN_4  15          // L298N in4 motors Left            GPIO(D8)
  
// Define pins for the HC-SR04 sensor
const int trigPin = 0;
const int echoPin = 4;

int relayPin = 16;
int pwmPin = 5;

int speedCar = 200;         // 100 - 255.
int speed_Coeff = 3;
float minDist = 40.0;
float distance;
//bool objectDetected = false;
int speed = 1000;
int setspeed = 1000; 

// Voltage divider resistor values
const float R1 = 10000.0; // 10k ohm
const float R2 = 1087.0;  // 1k ohm

const char* ssid = "Grass Cutting Robot"; // put WIFI SSID for creating AP     
const char* pass = "12345678"; // put WIFI password for creating AP
ESP8266WebServer server(80);

void setup() {
  // Initialize serial communication
  Serial.begin(9600);

  // Set trigger pin as output and echo pin as input
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(ENA, OUTPUT);  
  pinMode(IN_1, OUTPUT);
  pinMode(IN_2, OUTPUT);
  pinMode(IN_3, OUTPUT);
  pinMode(IN_4, OUTPUT);
  pinMode(relayPin, OUTPUT);

  // Attach the ESC signal wire to pin D2 (GPIO 4) on the NodeMCU
  esc.attach(pwmPin);

  // Set initial speed to zero
  //esc.writeMicroseconds(1000); // Sends minimum pulse width
  //delay(1000); // Wait for the ESC to arm

  // Connecting WiFi
  WiFi.mode(WIFI_AP);
  WiFi.softAP(ssid, pass);

  IPAddress myIP = WiFi.softAPIP();
  Serial.print("AP IP address: ");
  Serial.println(myIP);
 
  // Starting WEB-server 
  server.on ( "/", HTTP_handleRoot );
  server.on("/dat", HTTP_handleData);
  server.onNotFound ( HTTP_handleRoot );
  server.begin();

  esc.writeMicroseconds(speed);  // 1000us is usually the minimum signal to arm the ESC
  delay(2000);
}

float readVoltage() {
  int analogValue = analogRead(A0);
  float voltage = analogValue * (3.3 / 1023.0); // Voltage read at A0
  float inputVoltage = voltage * (R1 + R2) / R2; // Calculate actual input voltage using the voltage divider
  return inputVoltage;
}

// New function to handle voltage display with CORS
void HTTP_handleVoltage(void) {
  float voltage = readVoltage();
  String message = "Voltage: " + String(voltage) + " V";

  // Add CORS headers
  server.sendHeader("Access-Control-Allow-Origin", "*");
  server.sendHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  server.sendHeader("Access-Control-Allow-Headers", "Content-Type");

  server.send(200, "text/html", message);
}

void HTTP_handleData(void) {
  float voltage = readVoltage();
  String message = String(voltage) + "," +String(distance);

  // Add CORS headers
  server.sendHeader("Access-Control-Allow-Origin", "*");
  server.sendHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  server.sendHeader("Access-Control-Allow-Headers", "Content-Type");

  server.send(200, "text/html", message);
}

void loop() {
  float voltage = readVoltage();
  Serial.println(voltage);
  if(voltage < 9.1){
    digitalWrite(relayPin,LOW);
  }else{
    digitalWrite(relayPin,HIGH);
  }
  readDist();
  speed = setspeed;
  speed = constrain(speed, 1000, 2000);
  // Set the ESC speed
  if(distance > minDist){ 
    esc.writeMicroseconds(speed);
  }else{
    esc.writeMicroseconds(1000);
  }
  handleData();
}

void handleData(){
  server.handleClient();
    
  String command = server.arg("State");
  
  if (command == "F") goAhead();
  else if (command == "B") goBack();
  else if (command == "L") goLeft();
  else if (command == "R") goRight();
  else if (command == "I") escoff();
  else if (command == "G") escmax();
  else if (command == "J") escmin();
  else if (command == "O") objectLeft();
  else if (command == "P") objectRight();
  else if (command == "0") speedCar = 100;
  else if (command == "1") speedCar = 130;
  else if (command == "2") speedCar = 150;
  else if (command == "3") speedCar = 160;
  else if (command == "4") speedCar = 170;
  else if (command == "5") speedCar = 180;
  else if (command == "6") speedCar = 190;
  else if (command == "7") speedCar = 200;
  else if (command == "8") speedCar = 220;
  else if (command == "9") speedCar = 255;
  else if (command == "S") stopRobot();
}

void readDist(){
  // Send a 10us pulse to the trigger pin to start the measurement
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  // Measure the pulse duration on the echo pin
  long duration = pulseIn(echoPin, HIGH);

  // Convert the pulse duration to distance in cm
  distance = duration * 0.034 / 2;

  // Print the distance on the serial monitor
  /*Serial.print("Distance: ");
  Serial.print(distance);
  Serial.println(" cm");*/
  delay(10);
}

void HTTP_handleRoot(void) {

  if( server.hasArg("State") ){
    Serial.println(server.arg("State"));
  }
    // Add CORS headers
  server.sendHeader("Access-Control-Allow-Origin", "*");
  server.sendHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  server.sendHeader("Access-Control-Allow-Headers", "Content-Type");
  server.send ( 200, "text/html", "" );
  delay(1);
}

void escoff(){
  setspeed = 1000;
}

void escmax(){
  setspeed = 1400;
}

void escmin(){
  setspeed = 1300;
}

void goAhead(){ 
      if(distance > minDist){
      digitalWrite(IN_1, LOW);
      digitalWrite(IN_2, HIGH);

      digitalWrite(IN_3, LOW);
      digitalWrite(IN_4, HIGH);
      analogWrite(ENA, speedCar);
      escoff();
      
      }else{
        stopRobot();
        //speed = 0;
      }
  }

void goBack(){
      digitalWrite(IN_1, HIGH);
      digitalWrite(IN_2, LOW);

      digitalWrite(IN_3, HIGH);
      digitalWrite(IN_4, LOW);
      analogWrite(ENA, speedCar);
  }

void goRight(){ 
      digitalWrite(IN_1, HIGH);
      digitalWrite(IN_2, LOW);

      digitalWrite(IN_3, LOW);
      digitalWrite(IN_4, HIGH);
      analogWrite(ENA, 255);
  }

void goLeft(){
     
      digitalWrite(IN_1, LOW);
      digitalWrite(IN_2, 255);

      digitalWrite(IN_3, HIGH);
      digitalWrite(IN_4, LOW);
      analogWrite(ENA, speedCar);
  }

  void stopRobot(){  
   
      digitalWrite(IN_1, LOW);
      digitalWrite(IN_2, LOW);

      digitalWrite(IN_3, LOW);
      digitalWrite(IN_4, LOW);
      analogWrite(ENA, speedCar);
 }

 void objectLeft(){
    escoff();
    stopRobot();
    delay(1000);
    goRight();
    delay(200);
    stopRobot();
    delay(250);
 }

  void objectRight(){
    escoff();
    stopRobot();
    delay(1000);
    goLeft();
    delay(2000);
    stopRobot();
    delay(250);
 }
