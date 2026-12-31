"""Recipe: Defining processes in a subclass."""
import multiprocessing


class MyProcess(multiprocessing.Process):
    def run(self):  # start() runs this method in the new process
        print("called run method by %s" % self.name)


if __name__ == "__main__":
    for i in range(10):
        process = MyProcess()
        process.start()
        process.join()
