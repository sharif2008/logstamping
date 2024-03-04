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


def new_transaction(w3,contract, lines):
    hash_object = hashlib.sha256(lines.encode())
    hex_dig = hash_object.hexdigest()
    
    print("New transaciton with data : " + hex_dig)
    test_tx = contract.functions.set(hex_dig).transact()

    # wait for transaction to be mined
    test_receipt = w3.eth.wait_for_transaction_receipt(test_tx)
    
def verify_data(contract, lines):
    hash_object = hashlib.sha256(lines.encode())
    hex_dig = hash_object.hexdigest()
    result = contract.functions.get(hex_dig).call()
    return result


def load_contract(w3):
    # load contract abi
    abi_data = load_txt_file('build/abi.txt')
    # print(abi_data)
    # load contract bytecode
    contract_address = load_txt_file('build/address.txt')
    print('contract addres : ' + contract_address)
    # address = bytes.fromhex(contract_address)

    # Logger = w3.eth.contract(abi=abi_data, bytecode=bytecode)

    logger = w3.eth.contract(
        address=contract_address,
        abi=abi_data
    )
    return logger
