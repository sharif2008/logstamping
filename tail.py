import time


def tail(file):
    with open(file, "r") as f:
        f.seek(0, 2)
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.1)
                continue
            yield line


file = "app.log"
loglines = tail(file)

for line in loglines:
    print(line)
