import socket

with socket.create_connection(("127.0.0.1", 12000)) as client:
    client.sendall(input("\nEnter file name: ").encode())
    print("\nFrom Server:\n", client.recv(1024).decode(), sep="")