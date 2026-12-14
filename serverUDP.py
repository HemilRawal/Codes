import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.bind(("127.0.0.1", 12000))
    print("The server is ready to receive")
    while True:
        filename, addr = server.recvfrom(2048)
        with open(filename.decode(), "rb") as f:
            server.sendto(f.read(2048), addr)