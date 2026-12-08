
import threading
import time

from concurrent.futures import ThreadPoolExecutor


# Challenge 1: Print numbers using a thread

def print_numbers():

    for number in range(1, 11):
        print("Number:", number)


thread1 = threading.Thread(
    target=print_numbers
)

thread1.start()
thread1.join()


# Challenge 2: Two different threads

def message_one():
    print("Python Programming")


def message_two():
    print("Threading Practice")


thread2 = threading.Thread(target=message_one)
thread3 = threading.Thread(target=message_two)

thread2.start()
thread3.start()

thread2.join()
thread3.join()


# Challenge 3: Thread with arguments

def greet(name):
    print("Welcome", name)


thread4 = threading.Thread(
    target=greet,
    args=("Lalitendra",)
)

thread4.start()
thread4.join()


# Challenge 4: Display thread name

def display_thread():

    print(
        "Thread Name:",
        threading.current_thread().name
    )


thread5 = threading.Thread(
    target=display_thread,
    name="PythonWorker"
)

thread5.start()
thread5.join()


# Challenge 5: Create three threads

def worker(number):

    print("Worker", number, "is running")


threads = []

for number in range(1, 4):

    thread = threading.Thread(
        target=worker,
        args=(number,)
    )

    threads.append(thread)
    thread.start()


# Challenge 6: Wait for all threads

for thread in threads:
    thread.join()

print("All workers completed!")


# Challenge 7: Calculate squares

def calculate_square(number):

    print(
        number,
        "Square:",
        number * number
    )


thread6 = threading.Thread(
    target=calculate_square,
    args=(5,)
)

thread6.start()
thread6.join()


# Challenge 8: ThreadPoolExecutor

numbers = list(range(1, 11))


def square(number):
    return number * number


with ThreadPoolExecutor(max_workers=3) as executor:

    results = executor.map(square, numbers)

    print("\nSquare Results:")

    for result in results:
        print(result)


# Challenge 9: Shared counter with Lock

counter = 0

lock = threading.Lock()


def increase():

    global counter

    for _ in range(10000):

        with lock:
            counter += 1


threads = []

for _ in range(5):

    thread = threading.Thread(target=increase)

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()


print("\nFinal Counter:", counter)


# Challenge 10: Multithreaded Task Manager

def perform_task(task_name):

    print(task_name, "started")

    time.sleep(1)

    print(task_name, "completed")


def task_manager():

    task_names = [
        "Download Task",
        "Data Processing",
        "File Management",
        "Report Generation"
    ]

    with ThreadPoolExecutor(max_workers=4) as executor:

        futures = [
            executor.submit(perform_task, name)
            for name in task_names
        ]

        for future in futures:
            future.result()

    print("\nAll tasks completed successfully!")


task_manager()
