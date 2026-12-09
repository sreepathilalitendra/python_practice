import multiprocessing
import os

def task():
    print("Task is running")
    print("Process ID:", os.getpid())

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=task)
    p2 = multiprocessing.Process(target=task)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("All tasks completed")