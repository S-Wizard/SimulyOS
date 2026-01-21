import time

def memory_leak(step_mb=50):
    data = []
    while True:
        data.append(bytearray(step_mb * 1024 * 1024))
        time.sleep(1)

if __name__ == "__main__":
    memory_leak()
