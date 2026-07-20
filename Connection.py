"""
PROJETO FINAL - Cerebro em Python (todo o OSC fica aqui)
--------------------------------------------------------
Fluxo:  Arduino --UDP "1"-->  ESTE SCRIPT  --OSC /scene/1-->  MadMapper

O Arduino manda so um texto simples por UDP. Este script recebe,
traduz para a mensagem OSC e envia ao MadMapper. Toda a parte de OSC
esta AQUI - facil de mudar sem reprogramar o Arduino.

Antes de rodar:
  - pip install python-osc
  - No MadMapper: Preferences > OSC > OSC Input Port = 9010 (bate com MADMAPPER_PORT)
  - Libere o Python no firewall do Windows na primeira execucao (rede privada).
"""
import socket
import datetime
from pythonosc.udp_client import SimpleUDPClient

# ---------------- CONFIGURACAO ----------------
# Onde ESTE script escuta o Arduino (tem que bater com pcPort no .ino)
# 0.0.0.0 = escuta em TODAS as interfaces -> nao precisa mudar quando troca de rede.
ESCUTA_IP = "0.0.0.0"
ESCUTA_PORT = 8000

# Para onde reenviar (MadMapper, normalmente no mesmo PC)
MADMAPPER_IP = "127.0.0.1"
MADMAPPER_PORT = 9010      # = OSC Input Port do MadMapper

# Mapa: texto do Arduino -> ENDERECO OSC NATIVO do controle no MadMapper.
# Pegue o endereco na Control List do MadMapper (a linha do controle).
MAPA_CENAS = {
    "1": "/cues/selected/scenes/by_cell/col_1",
    "2": "/cues/selected/scenes/by_cell/col_2",
}

madmapper = SimpleUDPClient(MADMAPPER_IP, MADMAPPER_PORT)


def log(msg):
    agora = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{agora}] {msg}")


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((ESCUTA_IP, ESCUTA_PORT)) # porta do osc
    log(f"Cerebro no ar. Escutando o Arduino em {ESCUTA_IP}:{ESCUTA_PORT}")
    log(f"Reenviando OSC para o MadMapper em {MADMAPPER_IP}:{MADMAPPER_PORT}")
    log("Aguardando acionamentos... (Ctrl+C para sair)")



# funcionamento do codigo em arduino ide
    try:
        while True:
            dados, origem = sock.recvfrom(1024)
            texto = dados.decode("utf-8", errors="ignore").strip()

            cena = MAPA_CENAS.get(texto)
            if cena is None:
                log(f"Recebido '{texto}' de {origem[0]} (sem cena mapeada)")
                continue

            madmapper.send_message(cena, 1.0)
            log(f"'{texto}' de {origem[0]}  ->  MadMapper {cena}")#requisição do madmapper com via osc no python atraves do arduino 
    except KeyboardInterrupt:
        log("Encerrando o cerebro...")
    finally:
        sock.close()


if __name__ == "__main__":
    main()