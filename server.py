import threading
import socket

server_ip = socket.gethostbyname(socket.gethostname())
port = 7775
server_addr = (server_ip, port)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(server_addr)
server.listen()

header = 1024
format = 'ascii'
clients = []
nicknames = []

def brodcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            # In case of broken pipe
            client.close()
            if client in clients:
                clients.remove(client)

def handle(client):
    while True:
        try:
            message = client.recv(header).strip()
            if not message:
                continue  # Ignore empty messages
            brodcast(message)
        except:
            index = clients.index(client)
            client.close()
            clients.remove(client)

            nickname = nicknames[index]
            brodcast(f"{nickname} HAS LEFT THE CHAT".encode(format))
            nicknames.remove(nickname)
            break

def start():
    while True:
        client, address = server.accept()
        print(f"NEW CONNECTION FROM {address}")

        client.send('YOU NICKNAME IS: '.encode(format))
        nickname = client.recv(header).decode(format).strip()
        nicknames.append(nickname)
        clients.append(client)

        brodcast(f'{nickname} JOINED THE CHAT!'.encode(format))

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

start()
