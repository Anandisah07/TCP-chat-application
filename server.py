import socket
import threading

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5555))
server.listen()

clients = []
usernames = []

print("Server started...")

# send message to all
def broadcast(message):
    for client in clients:
        client.send(message)

# handle client
def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            username = usernames[index]
            usernames.remove(username)
            broadcast(f"{username} left the chat".encode())
            break

# receive new clients
def receive():
    while True:
        client, address = server.accept()
        print("Connected:", address)

        # ask username
        client.send("USERNAME".encode())
        username = client.recv(1024).decode()

        usernames.append(username)
        clients.append(client)

        print(f"{username} joined")

        broadcast(f"{username} joined the chat".encode())

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive()