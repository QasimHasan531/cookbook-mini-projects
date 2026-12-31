"""Target function kept in its own file (used by spawning_processes_namespace.py)."""


def myFunc(i):
    print("calling myFunc from process n°: %s" % i)
    for j in range(0, i):
        print("output from myFunc is :%s" % j)
