import threading
import os

def cpu_hog():
    while True:
        pass

if __name__ == "__main__":
    threads = []
    cores = os.cpu_count()

    for _ in range(cores):
        t = threading.Thread(target=cpu_hog)
        t.start()
        threads.append(t)

    for t in threads:
        t.join()
