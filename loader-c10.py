from web3 import Web3
from utils import *
from web3_utils import *
import hashlib
from queue import Queue

def test_contract(logger):
    input_sample = '1234'
    result = logger.functions.get(input_sample).call()
    print("Call with "+input_sample+", Resut: " + str(result))


def new_transaction(logger, data):
    print("New transaciton with data : " + data)
    test_tx = logger.functions.set(data).transact()

    # wait for transaction to be mined
    test_receipt = w3.eth.wait_for_transaction_receipt(test_tx)


def load_file(logger, path):
    with open(path, "r") as file:
        lines = file.readlines()
        for line in lines:
            print(line)
            load_queue.put(line);
            hash_object = hashlib.sha256(line.encode())
            hex_dig = hash_object.hexdigest()
            # new_transaction(logger, hex_dig)


load_queue = Queue()

if __name__ == "__main__":
    w3 = load_web3()
    logger = load_contract(w3)
    # load_data(logger)
    load_file(logger, "app.log")
