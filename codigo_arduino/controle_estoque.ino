#include "DHT.h"
#include "Servo.h"

Servo myservo;

int pos = 0; 
int buzzer= 8;
#define DHTPIN 9
#define button 7
#define DHTTYPE DHT11
 
bool aberto = false;

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  pinMode(button, INPUT);
  pinMode(buzzer, OUTPUT);

  dht.begin();
  myservo.attach(10);

  Serial.begin(9600);
  dht.begin();
}

void loop() {

  int button_action = digitalRead(button);
  float temperature = dht.readTemperature();

  if (!isnan(temperature)) {
    Serial.print("Temperatura: ");
    Serial.println(temperature);
  }


  if (temperature >= 25.8 && !aberto) {
    digitalWrite(buzzer, 1);
    abrir();
  }
  else if (temperature < 25.8 && aberto) {
    digitalWrite(buzzer, 0);
    fechar();
  }

 if (button_action == 1) {
    if (!aberto) { 
      abrir();
    } else {         // se estiver aberto
      fechar();
    }
    delay(300);
  }
}

void abrir() {
  for (int pos = 0; pos <= 180; pos++) {
    myservo.write(pos);
    delay(10);
  }
  aberto = true;
}

void fechar() {
  for (int pos = 180; pos >= 0; pos--) {
    myservo.write(pos);
    delay(10);
  }
  aberto = false;
}