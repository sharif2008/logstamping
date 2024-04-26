from web3 import Web3
from utils import *
from web3.middleware import geth_poa_middleware
import hashlib


def load_web3():
    http_provider = "http://localhost:8545"
    w3 = Web3(Web3.HTTPProvider(http_provider))
    w3.middleware_onion.inject(geth_poa_middleware, layer=0)
    w3.eth.default_account = w3.eth.accounts[0]
    return w3

def raw_contract(w3, abi_path, address_path):
    # load contract abi
    abi_data = load_txt_file(abi_path)
    #print(abi_data)
    # load contract bytecode
    address_plain = load_txt_file(address_path)
    print('contract addres : ' + address_plain)
    #address = bytes.fromhex(contract_address)

    contract = w3.eth.contract(
        address = Web3.to_checksum_address(address_plain),
        abi=abi_data
    )
    return contract

def load_contract(w3):
    # load contract abi
    abi_data = load_txt_file('build/abi.txt')
    #print(abi_data)
    # load contract bytecode
    contract_address = load_txt_file('build/address.txt')
    print('contract addres : ' + contract_address)
    #address = bytes.fromhex(contract_address)

    contract = w3.eth.contract(
        address=contract_address,
        abi=abi_data
    )
    return contract

def new_transaction(w3,contract, lines):
    hash_object = hashlib.sha256(lines.encode())
    hex_dig = hash_object.hexdigest()
    
    #print("New transaciton with data : " + hex_dig)
    test_tx = contract.functions.set(hex_dig).transact()

    #time.sleep(1)
    # wait for transaction to be mined
    test_receipt = w3.eth.wait_for_transaction_receipt(test_tx)
    return test_receipt

def raw_transaction(w3, contract, lines):
    hash_object = hashlib.sha256(lines.encode())
    hex_dig = hash_object.hexdigest()
    
    print("New transaciton with data : " + hex_dig)
    test_tx = contract.functions.set(hex_dig, lines).transact()

    #time.sleep(1)
    # wait for transaction to be mined
    test_receipt = w3.eth.wait_for_transaction_receipt(test_tx)
    return test_receipt
    
def verify_data(contract, lines):
    
    hash_object = hashlib.sha256(lines.encode())
    hex_dig = hash_object.hexdigest()
      
    result = contract.functions.get(hex_dig).call()
    return result



