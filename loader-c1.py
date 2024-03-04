from web3 import Web3
from utils import *
from web3_utils import *

from queue import Queue
from threading import Thread
from constants import *


done=False
chunk_size=1

def test_contract(logger):
    input_sample = '1234'
    result = logger.functions.get(input_sample).call()
    print("Call with "+input_sample+", Resut: " + str(result))


def load_file(queue, path):
    with open(path, "r") as file:
        lines = file.readlines()
        for line in lines:
            #print(line)
            queue.put(line);
            

def process_queue(queue,contract):
    while True:
        #print('Reading...')
        n = queue.qsize()  
        if(n==0):
            return;
        
        chunk=''
        for i in range(chunk_size):  
            line=queue.get();
            print(line)
            chunk+=line;
            #new_transaction(logger, line)
            
        new_transaction(w3, contract,chunk)    

big_queue = Queue()


if __name__ == "__main__":
    w3 = load_web3()
    contract = load_contract(w3)
    
    report_path=REPORT_PATH+'/c_'+str(chunk_size)+'.txt'
    
    before='before: '+ str(get_size(GETH_DATA_PATH)), 'bytes';
    print(before)
    write_file(report_path,  before)
    
    producer = Thread(target=load_file, args=(big_queue, 'app.log'))
    producer.start()
    
    time.sleep(1)
    
    consumer = Thread(target=process_queue, args=(big_queue,contract))
    consumer.start()

    producer.join()
    consumer.join()
    
    after='after: '+ str(get_size(GETH_DATA_PATH)), 'bytes';
    print(after)
    write_file(report_path,  after)
   
