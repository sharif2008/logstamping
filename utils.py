import json
import itertools
import threading
import time
import sys
import os
from constants import *
import datetime

def write_file(path, data, time=True):
    print('Writing to '+path)
    with open(path, 'a') as f:
        if time:
            f.write(str(datetime.datetime.now())+'-'+ str(data)+'\n')
        else:
            f.write(str(data)+'\n')
            

def write_plain(path, data, time=False):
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

def get_size(start_path = GETH_DATA_PATH):
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(start_path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            # skip if it is symbolic link
            if not os.path.islink(fp):
                total_size += os.path.getsize(fp)

    return total_size

def print_str(str_data):
    print(str(datetime.datetime.now())+'-'+ str(str_data)+'\n')    

def get_file_size(path):
    return  sum(1 for i in open(path, 'rb'));