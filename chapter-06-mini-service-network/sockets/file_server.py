"""Recipe: Socket file transfer. The server sends mytext.txt to each client.

Run this first, then file_client.py in another terminal. Stop with Ctrl+C.
"""
import os
import socket

HOST = "127.0.0.1"
PORT = 60000
FILENAME = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "mytext.txt")

s = socket.socket()  # IPv4 and TCP by default
s.bind((HOST, PORT))
s.listen(15)
s.settimeout(1.0)
print("Server listening....")

try:
    while True:
        try:
            conn, addr = s.accept()
        except socket.timeout:
            continue
        with conn:  # closes the connection, which tells the client we are done
            print("Got connection from", addr)
            data = conn.recv(1024)
            print("Server received", repr(data.decode()))

            # Send the file in pieces of 1024 bytes
            with open(FILENAME, "rb") as f:
                piece = f.read(1024)
                while piece:
                    conn.sendall(piece)
                    print("Sent", len(piece), "bytes")
                    piece = f.read(1024)
            print("Done sending")
except KeyboardInterrupt:
    print("Server stopped.")
finally:
    s.close()
