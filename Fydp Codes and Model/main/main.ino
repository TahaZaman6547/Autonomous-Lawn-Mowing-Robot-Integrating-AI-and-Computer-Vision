#include <Wire.h>
#include <ESP8266WiFi.h>
#include <WiFiClient.h> 
#include <ESP8266WebServer.h>
#include <Servo.h>

bool movingFwd = false;
int distState = 0;

#define TRIG_PIN D3  // Trig connected to D3 (GPIO0)
#define ECHO_PIN 3  // Echo connected to D4 (GPIO2) ⚠️ Note: Changed to D4, may cause boot issues.
#define SERVO_PIN D4 // Servo connected to D4 (GPIO2) - You may need a different pin

#define ENA   D0          // Enable/speed motors Left-Right   GPIO(D2)
#define IN_1  D5          // L298N in1 motors Rightx          GPIO(D5)
#define IN_2  D6          // L298N in2 motors Right           GPIO(D6)
#define IN_3  D7          // L298N in3 motors Left            GPIO(D7)
#define IN_4  D8          // L298N in4 motors Left  

// Create a Servo object to control the ESC
Servo esc;

//variables
// Voltage divider resistor values
const float R1 = 10000.0; // 10k ohm
const float R2 = 1087.0;  // 1k ohm

int speedCar = 200;         // 100 - 255.
float minDist = 40.0;
float distance = 0.0;
String direction;
//bool objectDetected = false;
int speed = 1000;
int setspeed = 1000;

String command;

const char* ssid = "Grass Cutting Robot"; // put WIFI SSID for creating AP     
const char* pass = "12345678"; // put WIFI password for creating AP
ESP8266WebServer server(80);

void setup() {
    Serial.begin(115200);
    
    pinMode(TRIG_PIN, OUTPUT);
    pinMode(ECHO_PIN, INPUT);
    pinMode(ENA, OUTPUT);  
    pinMode(IN_1, OUTPUT);
    pinMode(IN_2, OUTPUT);
    pinMode(IN_3, OUTPUT);
    pinMode(IN_4, OUTPUT);

    // Attach the ESC signal wire to pin D2 (GPIO 4) on the NodeMCU
    esc.attach(SERVO_PIN);

    Wire.begin();

    // Connecting WiFi
    WiFi.mode(WIFI_AP);
    WiFi.softAP(ssid, pass);

    IPAddress myIP = WiFi.softAPIP();
    Serial.print("AP IP address: ");
    Serial.println(myIP);
  
    // Starting WEB-server 
    server.on ( "/", HTTP_handleRoot );//192.168.4.1
    server.on("/dat", HTTP_handleData);
    server.onNotFound ( HTTP_handleRoot );
    server.begin();

    esc.writeMicroseconds(speed);  // 1000us is usually the minimum signal to arm the ESC
    delay(1000); 
}

float readVoltage() {
  int analogValue = analogRead(A0);
  float voltage = analogValue * (3.3 / 1023.0); // Voltage read at A0
  float inputVoltage = voltage * (R1 + R2) / R2; // Calculate actual input voltage using the voltage divider
  return inputVoltage;
}

// New function to handle voltage display with CORS
void HTTP_handleData(void) {
  float voltage = readVoltage();
  String message = String(voltage) + "," + String(distance);

  // Add CORS headers
  server.sendHeader("Access-Control-Allow-Origin", "*");
  server.sendHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  server.sendHeader("Access-Control-Allow-Headers", "Content-Type");

  server.send(200, "text/html", message);
}

void loop() {
  if(distState){
    distance = getDistance();
  }else{
    distance = 2000;
  }

    speed = setspeed;
    speed = constrain(speed, 1000, 2000);
    // Set the ESC speed
    if(distance > minDist){ 
      esc.writeMicroseconds(speed);
    }else{
      esc.writeMicroseconds(1000);
      //stopRobot();
      objectRight();
    }

    handleData();
}

void handleData(){
  server.handleClient();
    
  command = server.arg("State");
  
  if (command == "F") goAhead();
  else if (command == "B") goBack();
  else if (command == "L") goLeft();
  else if (command == "R") goRight();
  else if (command == "I") escoff();
  else if (command == "G") escmax();
  else if (command == "J") escmin();
  else if (command == "obs") minDist = server.arg("val").toFloat();
  else if (command == "dist") distState = server.arg("val").toInt();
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

void goAhead(){ 
    if(distance > minDist){
          movingFwd = true;
          digitalWrite(IN_1, LOW);
          digitalWrite(IN_2, HIGH);

          digitalWrite(IN_3, LOW);
          digitalWrite(IN_4, HIGH);
          analogWrite(ENA, speedCar);
        //escoff();
      }else{
        stopRobot();
        movingFwd = false;
        //speed = 0;
      }
}

void goBack(){
      movingFwd = false;
      digitalWrite(IN_1, HIGH);
      digitalWrite(IN_2, LOW);

      digitalWrite(IN_3, HIGH);
      digitalWrite(IN_4, LOW);
      analogWrite(ENA, speedCar);
  }

void goRight(){ 
      movingFwd = false;
      digitalWrite(IN_1, HIGH);
      digitalWrite(IN_2, LOW);

      digitalWrite(IN_3, LOW);
      digitalWrite(IN_4, HIGH);
      analogWrite(ENA, 255);
  }

void goLeft(){
      movingFwd = false;
      digitalWrite(IN_1, LOW);
      digitalWrite(IN_2, 255);

      digitalWrite(IN_3, HIGH);
      digitalWrite(IN_4, LOW);
      analogWrite(ENA, 255);
  }

  void stopRobot(){  
      movingFwd = false;
      digitalWrite(IN_1, LOW);
      digitalWrite(IN_2, LOW);

      digitalWrite(IN_3, LOW);
      digitalWrite(IN_4, LOW);
      analogWrite(ENA, speedCar);
 }

 void objectLeft(){
    movingFwd = false;
    escoff();
    stopRobot();
    delay(1000);
    goRight();
    delay(2000);
    stopRobot();
    delay(250);
 }

  void objectRight(){
    movingFwd = false;
    escoff();
    stopRobot();
    delay(1000);
    goLeft();
    delay(2000);
    stopRobot();
    delay(250);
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

// Function to measure distance
float getDistance() {
    digitalWrite(TRIG_PIN, LOW);
    delayMicroseconds(2);
    digitalWrite(TRIG_PIN, HIGH);
    delayMicroseconds(10);
    digitalWrite(TRIG_PIN, LOW);

    long duration = pulseIn(ECHO_PIN, HIGH);
    float distance = (duration * 0.0343) / 2;  // Convert to cm
    delay(10);
    return distance;
}