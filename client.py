import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 12345))

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            print(msg)
        except:
            break

def send():
    while True:
        msg = input()
        client.send(msg.encode())

threading.Thread(target=receive).start()
threading.Thread(target=send).start()