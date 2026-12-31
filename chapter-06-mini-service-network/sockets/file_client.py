"""Recipe: Socket file transfer. Save the server's file as received.txt."""
import os
import socket

HOST = "127.0.0.1"
PORT = 60000
FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "received.txt")

s = socket.socket()
s.connect((HOST, PORT))
s.sendall("HelloServer!".encode())

with open(FILENAME, "wb") as f:
    print("file opened")
    while True:
        print("receiving data...")
        data = s.recv(1024)
        if not data:  # empty means the server closed the connection
            break
        print("Data=>", data.decode(errors="replace"))
        f.write(data)

print("Successfully get the file")
s.close()
print("connection closed")
