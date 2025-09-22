import time
import random
from queue import PriorityQueue
from threading import Thread
import itertools


class Task:
    _counter = itertools.count()

    def __init__(self, priority, func, args):
        self.priority = priority
        self.func = func
        self.args = args
        self.count = next(Task._counter)

    def __call__(self):
        self.func(*self.args)

    def __str__(self):
        args_str = ', '.join(str(arg) for arg in self.args)
        return f"Task(priority={self.priority}).      {self.func.__name__}({args_str})"


class Producer(Thread):
    def __init__(self, queue, num_tasks=10):
        super().__init__()
        self.queue = queue
        self.num_tasks = num_tasks

    def run(self):
        print("Producer: Running")
        for _ in range(self.num_tasks):
            priority = random.randint(0, 10)
            sleep_time = random.random()
            task = Task(priority, time.sleep, (sleep_time,))
            self.queue.put((priority, task.count, task))
        self.queue.put((-1, -1, None))  # Сигнал завершения
        print("Producer: Done")


class Consumer(Thread):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):
        print("Consumer: Running")
        while True:
            priority, count, task = self.queue.get()
            if task is None:
                self.queue.task_done()
                break
            print(f">running {task}")
            task()
            self.queue.task_done()
        print("Consumer: Done")


if __name__ == "__main__":
    queue = PriorityQueue()
    producer = Producer(queue)
    consumer = Consumer(queue)

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()
