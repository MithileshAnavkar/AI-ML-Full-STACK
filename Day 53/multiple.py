import threading
import time

def download():
    print("Downloading started")
    time.sleep(2)
    print("Downloading completed")

t1 = threading.Thread(target=download)
t2 = threading.Thread(target=download)
t3 = threading.Thread(target=download)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All downloads completed")