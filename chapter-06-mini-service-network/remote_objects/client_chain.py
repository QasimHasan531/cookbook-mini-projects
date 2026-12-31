"""Recipe: Chain topology (client). Send a message into the chain at server 1."""
import Pyro4

obj = Pyro4.Proxy("PYRONAME:example.chainTopology.1")
print("Result=%s" % obj.process(["hello"]))
