"""Recipe: Remote method invocation with Pyro4 (client)."""
import Pyro4

name = input("What is your name? ").strip()
# A proxy looks like a local object, but its methods run in the server
server = Pyro4.Proxy("PYRONAME:server")
print(server.welcomeMessage(name))
