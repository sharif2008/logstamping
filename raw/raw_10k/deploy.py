
import json
from web3 import Web3
from solcx import install_solc

import solcx
from solcx import compile_source
from web3.middleware import geth_poa_middleware

# local
import sys
sys.path.append('../')
from utils import *
from web3_utils import load_web3


def deploy_func(w3):
    solc_ver = "0.8.10"
    print('solc_ver :' + solc_ver)
    # solcx.install_solc(version=solc_ver)
    compiled_sol = solcx.compile_files(
        ["Logger.sol"], output_values=["abi", "bin"], solc_version=solc_ver
    )
    # retrieve the contract interface
    contract_id, contract_interface = compiled_sol.popitem()
    bytecode = contract_interface['bin']
    abi = contract_interface['abi']
    # print(abi)
    # print(bytecode)
    write_plain('abi.txt', json.dumps(abi))

    contract = w3.eth.contract(abi=abi, bytecode=bytecode)
    print('Deploying  to ' + w3.provider.endpoint_uri)
    
    ## moved to utils
    #w3.eth.default_account = w3.eth.accounts[0]

    # Submit the transaction that deploys the contract
    tx_hash = contract.constructor().transact()
    # print(tx_hash)

    # Wait for the transaction to be mined, and get the transaction receipt
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

    # print contract address
    print('Deployed contract address: ' + tx_receipt.contractAddress)
    write_plain('address.txt', tx_receipt.contractAddress)

    contract = w3.eth.contract(
        address=tx_receipt.contractAddress,
        abi=abi
    )
    return contract


def test_deployment(contract):
    # Get if record exists
    input_key = '1234'
    input_data = 'abcd'
    before_result = contract.functions.get(input_key).call()
    print("Call before setting, Resut: " + str(before_result))
    # new test transaction
    test_tx = contract.functions.set(input_key, input_data).transact()
    print("test transaciton with input data " + input_data)
    # wait for transaction to be mined
    test_receipt = w3.eth.wait_for_transaction_receipt(test_tx)

    after_result = contract.functions.get(input_key).call()
    print("Call after setting, Resut: " + str(after_result))


if __name__ == "__main__":
    w3 = load_web3()
    #w3.middleware_onion.inject(geth_poa_middleware, layer=0)
    contract = deploy_func(w3)
    test_deployment(contract)
