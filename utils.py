import json
import itertools
import threading
import time
import sys

def write_file(path, data):
    print('Writing to '+path)
    with open(path, 'w') as f:
        f.write(str(data))


def load_json_file(path):
    with open(path) as f:
        data = json.load(f)
        return data


def load_txt_file(path):
    with open(path, 'r') as f:
        data = f.read()
        return data



