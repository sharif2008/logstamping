from web3 import Web3
from utils import *


def load_web3():
    http_provider = "http://localhost:8545"
    w3 = Web3(Web3.HTTPProvider(http_provider))
    return w3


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
