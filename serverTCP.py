import socket

with socket.create_server(("127.0.0.1", 12000)) as server:
    while True:
        print("The server is ready to receive")
        conn, _ = server.accept()
        with conn, open(conn.recv(1024).decode(), "rb") as f:
            conn.sendall(f.read(1024)) 