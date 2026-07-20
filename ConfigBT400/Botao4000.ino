#include <WiFiS3.h>
#include <WiFiUdp.h>
//Variáveis para conectar ao wifi( id e senha)
char ssid[] = "PLEXUSUX";
char pass[] = "Supermax77";


IPAddress pcIP(192, 168, 15, 3);
const unsigned int pcPort = 8000;   // porta onde o Python escuta (NAO e a do MadMapper)
const unsigned int portaLocalUdp = 8888;  // porta local do Arduino (qualquer valor pode ser colocado na porta)

//Botões e variáveis para estabilizar o rebounce do dispositivo
const int NUM_BOTOES = 1;
const int pinos[NUM_BOTOES]        = { 8 };
const char* mensagens[NUM_BOTOES]  = { "1" };   // texto enviado por UDP
const unsigned long ESTAVEL_MS = 80;            // tempo que a leitura precisa para ficar estabilizada

int ultimaLeitura[NUM_BOTOES]     = { HIGH };
int estadoConfirmado[NUM_BOTOES]  = { HIGH };
unsigned long tMudou[NUM_BOTOES]  = { 0 };


WiFiUDP Udp;

void conectarWiFi() {
  Serial.print("Conectando ao WiFi: ");
  Serial.println(ssid);
  WiFi.begin(ssid, pass);

  while (WiFi.status() != WL_CONNECTED || WiFi.localIP() == IPAddress(0, 0, 0, 0)) {
    delay(1000);
    Serial.print("  status=");
    Serial.print(WiFi.status());     // 3 = conectado; 1 = SSID nao achado; 4 = falha (senha?)
    Serial.print("  ip=");
    Serial.println(WiFi.localIP());

    tentativas++;
    if (tentativas % 8 == 0) {        // a cada ~8s, tenta reconectar do zero
      Serial.println("  ...tentando de novo");
      WiFi.disconnect();
      delay(500);
      WiFi.begin(ssid, pass);
    }
  }

  Serial.print("Wifi conectado com o IP do Arduino: ");
  Serial.println(WiFi.localIP());
}

void enviarUDP(const char* msg) {
  Udp.beginPacket(pcIP, pcPort);
  Udp.print(msg);
  int ok = Udp.endPacket();   // 1 = enviado com sucesso; 0 = falhou
  if (ok == 1) {
    Serial.print("UDP enviado (OK): ");
    Serial.println(msg);
  } else {
    Serial.println("FALHA ao enviar UDP (endPacket=0)");
  }
}

void setup() {
  Serial.begin(9600);
  for (int i = 0; i < NUM_BOTOES; i++) {
    pinMode(pinos[i], INPUT_PULLUP);
  }


  conectarWiFi();
  Udp.begin(portaLocalUdp);   // ESSENCIAL: inicializa o socket UDP para poder enviar
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) {
    conectarWiFi();
  }

  for (int i = 0; i < NUM_BOTOES; i++) {
    int leitura = digitalRead(pinos[i]);

    // Reinicia o cronometro deste botao a cada tremida da leitura crua.
    if (leitura != ultimaLeitura[i]) {
      ultimaLeitura[i] = leitura;
      tMudou[i] = millis();
    }

    // So aceita a leitura apos ela ficar firme por ESTAVEL_MS.
    if (millis() - tMudou[i] > ESTAVEL_MS) {
      if (leitura != estadoConfirmado[i]) {
        estadoConfirmado[i] = leitura;
        // LOW = acionado. Manda o texto UDP apenas na borda de acionamento.
        if (estadoConfirmado[i] == LOW) {
          enviarUDP(mensagens[i]);
        }
      }
    }
  }
}