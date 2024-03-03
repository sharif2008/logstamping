import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from queue import Queue


class MyHandler(FileSystemEventHandler):
    def __init__(self, file):
        self.file = file
        self.position = file.tell()

    def on_modified(self, event):
        # print(event.src_path)
        # if event.src_path == self.file.name:
        size = self.file.seek(0, 2)
        if self.position < size:
            self.file.seek(self.position)
            chunk = self.file.read(size - self.position)
            for line in chunk.splitlines():
                # print(">>" + line)
                big_queue.put(line)

            self.position = size


file = open('app.log', 'r')
handler = MyHandler(file)

observer = Observer()
observer.schedule(handler, '.', recursive=False)
observer.start()

## init the queue
big_queue = Queue()


try:
    counter = 0
    while True:
        print("Checking...")
        if (not big_queue.empty()):
            print('<<'+big_queue.get()) 
            '''counter += 1
            if (counter == 1000000000):
                raise KeyboardInterrupt() '''
        time.sleep(1)

except KeyboardInterrupt:
    observer.stop()

observer.join()