"""Recipe: Python socket module. Ask the time server for the time."""
import socket

HOST = "127.0.0.1"
PORT = 9999

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
tm = s.recv(1024)  # receive at most 1024 bytes
s.close()
print("Time connection server:%s" % tm.decode("ascii"))
