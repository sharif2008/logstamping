from web3 import Web3
from queue import Queue
from threading import Thread
import sys

sys.path.append('../')
from utils import *
from web3_utils import *
from constants import *


done=False
chunk_size=1
NEXT_SIZE=10000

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

def process_queue(queue,contract):
    line_count=0
    while True:
        #print('Reading...')
        n = queue.qsize()  
        if(n==0):
            print('Total line processed: '+str(line_count))  
            print('Queue is empty')
            return;
        
        lines=''
        for i in range(chunk_size):
            try: 	  
                line=queue.get(False);
                #print(lines)
                lines+=line;
                line_count+=1
            except:
                print('Exception...')
            
        raw_transaction(w3, contract,lines)
        
        if line_count%NEXT_SIZE==0:     
            print_str('Line processed: '+ str(line_count))    
            

big_queue = Queue()


if __name__ == "__main__":
    w3 = load_web3()
    contract =raw_contract(w3,'./abi.txt','./address.txt')
   
    report_path='../'+REPORT_PATH+'/raw_14m_'+str(chunk_size)+'.txt'

    
    before='before: '+ str(get_size(GETH_DATA_PATH)), 'bytes';
    print(before)
    
    write_file(report_path,  before)
    write_file(report_path,'chunk size: '+ str(chunk_size))
    
    producer = Thread(target=load_file, args=(big_queue, '../fake.log'))
    producer.start()
    
    time.sleep(10)
    
    consumer = Thread(target=process_queue, args=(big_queue,contract))
    consumer.start()

    producer.join()
    consumer.join()
    
    after='after: '+ str(get_size(GETH_DATA_PATH)), 'bytes';
    print(after)
    write_file(report_path,  after)
   
