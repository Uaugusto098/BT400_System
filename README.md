# BT400_System

Ponte de comunicação entre um sensor de presença e softwares de mídia, criada para acionar cenas de uma sala de imersão por gesto.

Quando o visitante aproxima a mão do sensor, o Arduino envia o evento pela rede local, um serviço em Python traduz esse evento em uma mensagem OSC e o software de mídia troca a cena nos projetores. O resultado é a sensação de que a própria pessoa "liga" a sala.

---

## Visão geral

```
Sensor de presença
        │  (leitura digital)
Arduino UNO R4 WiFi
        │  UDP  ·  rede local (BT4000 Intelbras)
Servidor Python
        │  OSC
Software de mídia  ──►  Projetores / Cena
        │
Interface Flet (logs e monitoramento)
```

## Funcionalidades

- Leitura do sensor de presença e envio do evento via Wi-Fi (UDP).
- Servidor Python que escuta a rede e converte eventos em mensagens OSC.
- Disparo de cena em qualquer software de mídia compatível com OSC.
- Interface em Flet com log em tempo real dos eventos e dos comandos enviados.
- Execução em threads separadas para não bloquear a interface durante a escuta da rede.

## Stack

| Camada | Tecnologia |
| --- | --- |
| Firmware | C++ (Arduino UNO R4 WiFi) |
| Rede | UDP · OSC |
| Backend | Python 3.10+ |
| Interface | Flet |
| Infraestrutura | Roteador BT4000 Intelbras |

## Dependências

**Arduino (C++)**
- `WiFiS3`
- `WiFiUDP`

**Python**
- `socket`
- `threading`
- `datetime`
- `python-osc` (`SimpleUDPClient`)
- `flet`


## Estrutura

```
BT400_System/
├── firmware/           # Sketch Arduino (C++)
├── src/                # Servidor UDP, cliente OSC e interface Flet
├── requirements.txt
└── README.md
```



## Licença

Projeto Profissional desenvolvido para a empresa PLEXUS UX TECNOLOGIA.