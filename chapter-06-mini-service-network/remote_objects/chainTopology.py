"""Recipe: Chaining objects with Pyro4. One link of the chain."""
import Pyro4


@Pyro4.expose
class Chain(object):
    def __init__(self, name, next_server):
        self.name = name
        self.next_serverName = next_server

    def process(self, message):
        # If our name is already in the message, it has gone all the way round
        if self.name in message:
            print("Back at %s;the chain is closed!" % self.name)
            return ["complete at " + self.name]

        print("%s forwarding the message to the object %s"
              % (self.name, self.next_serverName))
        message.append(self.name)
        # A new proxy for each call: a Pyro4 proxy belongs to one thread
        with Pyro4.Proxy("PYRONAME:example.chainTopology."
                         + self.next_serverName) as next_server:
            result = next_server.process(message)
        result.insert(0, "passed on from " + self.name)
        return result
