import socket
import threading


server_ip = socket.gethostbyname(socket.gethostname())
port = 7775
server_addr = (server_ip, port)
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(server_addr)
header = 1024
format = 'ascii'
nickname = input("What is your nickname: ")

def recive():
    while True:    
        try:
            message = client.recv(header).decode(format)
            if message == 'YOU NICKNAME IS: ':
                client.send(nickname.encode(format))
            else:
                print(message)
        except:
            print("a problem happend we are exiting")
            client.close()
            break
    
def send():
    while True:
        message = input(f"{nickname}: ")
        client.send(message.encode(format))
        if message == "exit":
            break
recive_thread = threading.Thread(target=recive)
recive_thread.start()
send_thread = threading.Thread(target=send)
send_thread.start()