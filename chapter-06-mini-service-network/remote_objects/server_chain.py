"""Recipe: Chain topology. Run one copy for each of the three servers.

Usage:  python server_chain.py <1 | 2 | 3>
"""
import sys

import Pyro4

import chainTopology

# current server -> next server (3 leads back to 1)
NEXT_SERVER = {"1": "2", "2": "3", "3": "1"}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in NEXT_SERVER:
        sys.exit(__doc__)

    current_server = sys.argv[1]
    servername = "example.chainTopology." + current_server

    daemon = Pyro4.Daemon()
    obj = chainTopology.Chain(current_server, NEXT_SERVER[current_server])
    uri = daemon.register(obj)
    ns = Pyro4.locateNS()
    ns.register(servername, uri)

    print("server_%s started " % current_server)
    daemon.requestLoop()
