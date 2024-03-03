from web3 import Web3
from utils import *
from web3_utils import *
import hashlib
from queue import Queue
from threading import Thread


done=False

def test_contract(logger):
    input_sample = '1234'
    result = logger.functions.get(input_sample).call()
    print("Call with "+input_sample+", Resut: " + str(result))


def new_transaction(contract, lines):
    hash_object = hashlib.sha256(lines.encode())
    hex_dig = hash_object.hexdigest()
    
    print("New transaciton with data : " + hex_dig)
    test_tx = contract.functions.set(hex_dig).transact()

    # wait for transaction to be mined
    #test_receipt = w3.eth.wait_for_transaction_receipt(test_tx)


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
        for i in range(1):  
            line=queue.get();
            print(line)
            chunk+=line;
            #new_transaction(logger, line)
            
        new_transaction(contract,chunk)    

big_queue = Queue()


if __name__ == "__main__":
    w3 = load_web3()
    contract = load_contract(w3)
    # load_data(logger)
    
    producer = Thread(target=load_file, args=(big_queue, 'app.log'))
    producer.start()
    
    time.sleep(1)
    
    consumer = Thread(target=process_queue, args=(big_queue,contract))
    consumer.start()

    producer.join()
    consumer.join()
   
