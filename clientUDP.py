import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
    client.sendto(input("\nEnter file name: ").encode(), ("127.0.0.1", 12000))
    print("\nReply from Server:\n", client.recvfrom(2048)[0].decode(), sep="")