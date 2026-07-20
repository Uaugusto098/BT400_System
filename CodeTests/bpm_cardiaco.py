from pythonosc import udp_client
import serial

client_madmapper = udp_client.SimpleUDPClient('127.0.0.1', 9010)
last_value=0.0

with serial.Serial("COM13",9600,timeout=2) as ser:
     
     while True:
        try:
            botao = ser.readline()
            output_button = botao.decode('UTF-8', errors='ignore').strip()

            if output_button == "":
                continue  
            
            try:
                value = float(output_button)
            except ValueError:
                continue  

                
            client_madmapper.send_message("/master/Global BPM/BPM", value)
            print(value)
            last_value = value 
            
        except KeyboardInterrupt:
            ser.close()
            break
