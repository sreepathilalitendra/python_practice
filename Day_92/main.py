
import threading
import time


# Example 1: Normal function

def task_one():
    for number in range(1, 4):
        print("Task One:", number)
        time.sleep(1)


def task_two():
    for number in range(1, 4):
        print("Task Two:", number)
        time.sleep(1)


# Example 2: Run functions normally

print("\nNormal Execution")

task_one()
task_two()


# Example 3: Create threads

print("\nThread Execution")

thread1 = threading.Thread(target=task_one)
thread2 = threading.Thread(target=task_two)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("Both threads completed!")


# Example 4: Thread with arguments

def greet(name):
    print("Hello", name)


thread3 = threading.Thread(
    target=greet,
    args=("Lalitendra",)
)

thread3.start()
thread3.join()


# Example 5: Current thread information

def show_thread():
    print(
        "Current Thread:",
        threading.current_thread().name
    )


thread4 = threading.Thread(
    target=show_thread,
    name="MyWorker"
)

thread4.start()
thread4.join()


# Example 6: Using a lock

counter = 0

lock = threading.Lock()


def increase_counter():

    global counter

    for _ in range(10000):

        with lock:
            counter += 1


threads = []

for _ in range(5):

    thread = threading.Thread(
        target=increase_counter
    )

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()


print("Final Counter:", counter)


print("\nProgram Completed!")
