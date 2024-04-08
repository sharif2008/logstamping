from web3 import Web3
from utils import *
from web3_utils import *

from queue import Queue
from threading import Thread
from constants import *


done=False
chunk_size=1
NEXT_SIZE=10000
TOTAL=0

def test_contract(logger):
    input_sample = '1234'
    result = logger.functions.get(input_sample).call()
    print("Call with "+input_sample+", Resut: " + str(result))


def load_file(queue, path):
    with open(path) as infile:
        line_count=0
        for line in infile:
            #print(line)
            queue.put(line);
            line_count+=1
            
        print('Total line read: '+str(line_count))
	TOTAL=line_count 

def process_queue(queue,contract):
    line_count=0
    while True:
        #print('Reading...')
        n = queue.qsize()  
        if(n==0and  TOTAL==line_count):
            print('Total line processed: '+str(line_count))  
            print('Queue is empty')
            return;
        
        
        for i in range(chunk_size):  
            line=queue.get();          
            line_count+=1
            
        #new_transaction(w3, contract,lines)
        
        if line_count%NEXT_SIZE==0:     
            print_str('Line processed: '+ str(line_count))    
            

big_queue = Queue()


if __name__ == "__main__":
    w3 = load_web3()
    contract =load_contract(w3)
   
    producer = Thread(target=load_file, args=(big_queue, 'app.log'))
    producer.start()
    
    time.sleep(10)
    
    consumer = Thread(target=process_queue, args=(big_queue,contract))
    consumer.start()

    producer.join()
    consumer.join()
    
    print('End of test')
   
