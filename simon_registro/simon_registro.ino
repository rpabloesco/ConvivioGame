const byte LEDS[4]    = {2, 3, 4, 5};
const byte BOTONES[4] = {8, 9, 10, 11};
const byte BUZZER     = 12;
const int  TONOS[4]   = {262, 330, 392, 523};

// ----- Ajusta la dificultad aquí -----
const byte LARGO     = 8;     // cantidad de colores en la secuencia
const int  ENCENDIDO = 250;   // ms que dura cada color (menos = más difícil)
const int  PAUSA     = 100;   // ms entre colores
// -------------------------------------

byte secuencia[LARGO];

void setup() {
  Serial.begin(9600);                  // comunicación con la PC
  for (byte i = 0; i < 4; i++) {
    pinMode(LEDS[i], OUTPUT);
    pinMode(BOTONES[i], INPUT_PULLUP);
  }
  pinMode(BUZZER, OUTPUT);
}

void loop() {
  esperarInicio();
  Serial.println("INICIO");
  delay(700);

  for (byte i = 0; i < LARGO; i++) {   // crea y muestra la secuencia
    secuencia[i] = random(4);
    mostrar(secuencia[i], ENCENDIDO);
    delay(PAUSA);
  }

  for (byte i = 0; i < LARGO; i++) {   // turno del jugador
    if (leerBoton() != secuencia[i]) {
      avisar("PERDIO", i);
      perder();
      return;
    }
  }
  avisar("GANO", LARGO);
  delay(300);
  ganar();
}

// Envía a la PC, por ejemplo: PERDIO,3,8
void avisar(const char *resultado, byte aciertos) {
  Serial.print(resultado);
  Serial.print(',');
  Serial.print(aciertos);
  Serial.print(',');
  Serial.println(LARGO);
}

void mostrar(byte i, int duracion) {
  digitalWrite(LEDS[i], HIGH);
  tone(BUZZER, TONOS[i]);
  delay(duracion);
  digitalWrite(LEDS[i], LOW);
  noTone(BUZZER);
}

void esperarInicio() {
  while (true) {
    bool encendido = (millis() / 500) % 2;
    for (byte i = 0; i < 4; i++) digitalWrite(LEDS[i], encendido);

    for (byte i = 0; i < 4; i++) {
      if (digitalRead(BOTONES[i]) == LOW) {
        randomSeed(micros());          // secuencia distinta cada vez
        for (byte j = 0; j < 4; j++) digitalWrite(LEDS[j], LOW);
        while (digitalRead(BOTONES[i]) == LOW) {}
        delay(300);
        return;
      }
    }
  }
}

// Devuelve el botón presionado, o -1 si pasan 5 segundos
int leerBoton() {
  unsigned long inicio = millis();
  while (millis() - inicio < 5000) {
    for (byte i = 0; i < 4; i++) {
      if (digitalRead(BOTONES[i]) == LOW) {
        digitalWrite(LEDS[i], HIGH);
        tone(BUZZER, TONOS[i]);
        delay(30);
        while (digitalRead(BOTONES[i]) == LOW) {}
        digitalWrite(LEDS[i], LOW);
        noTone(BUZZER);
        delay(50);
        return i;
      }
    }
  }
  return -1;
}

void perder() {
  for (byte i = 0; i < 4; i++) digitalWrite(LEDS[i], HIGH);
  tone(BUZZER, 100);
  delay(1500);
  noTone(BUZZER);
  for (byte i = 0; i < 4; i++) digitalWrite(LEDS[i], LOW);
  delay(1000);
}

void ganar() {
  for (byte v = 0; v < 3; v++) {
    for (byte i = 0; i < 4; i++) mostrar(i, 100);
  }
  delay(1000);
}
