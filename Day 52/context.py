import time

class Timer:

    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        end = time.time()
        print("Time taken:", end - self.start)


with Timer():
    time.sleep(2)
    print("Task completed")