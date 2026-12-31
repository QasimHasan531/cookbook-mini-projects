"""Recipe: Python socket module. A server that tells each client the time.

Run this first, then time_client.py in another terminal. Stop with Ctrl+C.
"""
import socket
import time

HOST = "127.0.0.1"  # this computer only
PORT = 9999

# AF_INET = IPv4 addresses, SOCK_STREAM = TCP
serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serversocket.bind((HOST, PORT))
serversocket.listen(5)        # up to 5 clients may wait in the queue
serversocket.settimeout(1.0)  # wake up each second, so Ctrl+C works on Windows
print("Time server listening on port", PORT)

try:
    while True:
        try:
            # accept() gives a new socket just for this client
            clientsocket, addr = serversocket.accept()
        except socket.timeout:
            continue
        print("Connected with[addr],[port]%s" % str(addr))
        currentTime = time.ctime(time.time()) + "\r\n"
        clientsocket.sendall(currentTime.encode("ascii"))
        clientsocket.close()
except KeyboardInterrupt:
    print("Server stopped.")
finally:
    serversocket.close()
