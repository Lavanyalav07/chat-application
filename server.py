import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 12345))
server.listen(2)

clients = []

print("Server started...")

def handle(client):
    while True:
        try:
            msg = client.recv(1024)
            for c in clients:
                if c != client:
                    c.send(msg)
        except:
            clients.remove(client)
            client.close()
            break

while True:
    client, addr = server.accept()
    print(f"Connected with {addr}")
    clients.append(client)
    thread = threading.Thread(target=handle, args=(client,))
    thread.start()