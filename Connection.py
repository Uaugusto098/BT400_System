import socket
import datetime
import threading
from pythonosc.udp_client import SimpleUDPClient
import flet as ft
from flet import *



#Conexões e envios
ESCUTA_IP = "0.0.0.0"
ESCUTA_PORT = 8000
MADMAPPER_IP = "127.0.0.1"
MADMAPPER_PORT = 9010
MAPA_CENAS = {
    "1": "/cues/selected/scenes/by_cell/col_1",
}
madmapper = SimpleUDPClient(MADMAPPER_IP, MADMAPPER_PORT)



#Variáveis para log visual e servidor de escuta
log_view = None
servidor_ativo = False



#Lógica do log visual para acompanhar o processo de envios
def log(msg):
    time_now = datetime.datetime.now().strftime("%H:%M:%S")
    linha = f"[{time_now}] {msg}"
    print(linha)  #obs codigo fonte 
    

    if log_view is not None:
        log_view.controls.append(
            ft.Text(linha, size=12, color=ft.Colors.WHITE, selectable=True)
        )
        try:
            log_view.update()
        except Exception:
            pass


def socket_connection():
    global servidor_ativo
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # cria conexao UDP (IPv4)
        sock.bind((ESCUTA_IP, ESCUTA_PORT))  # porta do osc
    except OSError as erro:
        log(f"ERRO ao abrir a porta {ESCUTA_PORT}: {erro}")
        servidor_ativo = False
        return

    log(f"Conexão OK. Arduino conectado em {ESCUTA_IP}:{ESCUTA_PORT}")
    log(f"Reenviando OSC para o Software Midia em {MADMAPPER_IP}:{MADMAPPER_PORT}")
    log("Aguardando comandos...")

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
            log(f"'{texto}' de {origem[0]}  ->  MadMapper {cena}")  
    finally:
        sock.close()
        servidor_ativo = False


        #Função para iniciar a sessão a partir do servidor ativo para captar as mensagens e exibir no log

def iniciar_sessao(e):
    global servidor_ativo
    if servidor_ativo:
        log("Sessao ja esta ativa.")
        return
    servidor_ativo = True
    threading.Thread(target=socket_connection, daemon=True).start()#thread rodando separado para melhor otimização 


def main(page: ft.Page):
    global log_view
    page.title = "Conexão do Arduino"
    page.window.width = 460
    page.window.height = 460 
    page.window.always_on_top = True
    page.window.resizable=False
    page.window.maximizable=False

    icon_arduino = ft.Image(
        src="Images/arduino_icon.png"
    )
    icon_plexus = ft.Image(
        src="Images/plexus.png"
    )
    content_icon = ft.Container(

        content=ft.Row(
            controls=[icon_plexus, icon_arduino]),
        width=500,
        height=70
    )

   
    button_begin = ft.Container(

        expand=True,
        width=200,
        height=50,
        padding=45,

        content=ft.Column(
            controls=[
                ft.Button(
                    content="Iniciar Sessão", on_click=iniciar_sessao,
                    style=ft.ButtonStyle(
                        color={
                            ft.ControlState.HOVERED: ft.Colors.WHITE,
                            ft.ControlState.FOCUSED: ft.Colors.WHITE,
                            ft.ControlState.DEFAULT: ft.Colors.WHITE,
                        },
                        bgcolor={
                            ft.ControlState.FOCUSED: ft.Colors.PINK_200,
                            ft.ControlState.DEFAULT: ft.Colors.WHITE_10,
                        },
                        padding={ft.ControlState.HOVERED: 10},
                        overlay_color=ft.Colors.TRANSPARENT,
                        elevation={
                            ft.ControlState.DEFAULT: 0,
                            ft.ControlState.HOVERED: 5,
                            ft.ControlState.PRESSED: 10,
                        },
                        animation_duration=500,
                        side={
                            ft.ControlState.DEFAULT: ft.BorderSide(
                                1, color=ft.Colors.PURPLE
                            ),
                            ft.ControlState.HOVERED: ft.BorderSide(
                                3, color=ft.Colors.PURPLE
                            ),
                            ft.ControlState.PRESSED: ft.BorderSide(
                                6, color=ft.Colors.PURPLE
                            ),
                        },
                        shape={
                            ft.ControlState.HOVERED: ft.StadiumBorder(
                                # radius=20
                            ),
                            ft.ControlState.DEFAULT: ft.StadiumBorder(
                                # radius=2
                            ),
                        }
                    )
                )]))

    
    log_view = ft.ListView(
        expand=False,
        height=180,
        spacing=2,
        padding=10,
        auto_scroll=True,
    )
    log_box = ft.Container(
        content=log_view,
        width=280,
        height=190,
        bgcolor=ft.Colors.BLACK,
        border=ft.Border.all(1, ft.Colors.PURPLE),
        border_radius=8,
        padding=6,
    )

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    page.add(content_icon, button_begin, log_box)

    page.update()


if __name__ == "__main__":
    ft.run(main)