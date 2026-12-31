"""Recipe: Remote method invocation with Pyro4 (server).

Start the name server first:  python -m Pyro4.naming
"""
import Pyro4


class Server(object):
    @Pyro4.expose  # only exposed methods can be called remotely
    def welcomeMessage(self, name):
        return "Hi welcome " + str(name)


def startServer():
    server = Server()
    daemon = Pyro4.Daemon()         # receives the incoming calls
    ns = Pyro4.locateNS()           # finds the running name server
    uri = daemon.register(server)   # gives the object an address
    ns.register("server", uri)      # lets clients find it by name
    print("Ready. Object uri =", uri)
    daemon.requestLoop()            # wait for calls until stopped


if __name__ == "__main__":
    startServer()
