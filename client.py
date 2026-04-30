import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5555))

username = input("Enter your username: ")

# receive messages
def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            if message == "USERNAME":
                client.send(username.encode())
            else:
                print(message)
        except:
            break

# send messages
def write():
    while True:
        message = f"{username}: {input('')}"
        client.send(message.encode())

threading.Thread(target=receive).start()
threading.Thread(target=write).start()