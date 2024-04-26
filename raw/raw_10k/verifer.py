
import itertools
from web3 import Web3
import hashlib
import time

###########
import sys
sys.path.append('../')
from utils import  write_file, get_size
from web3_utils import load_web3,raw_contract, raw_transaction, verify_data
from constants import *



done = False
N=1

def animate():
    for c in itertools.cycle(['|', '/', '-', '\\']):
        if done:
            break
        sys.stdout.write('\rVerifying ' + c)
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write('\rDone!     ')


def verify_file(contract, path):
    total_count = 0
    verified_count = 0
    failed_count = 0

    with open(path, "r") as file:
        lines = []
        chunk_index=0
        with open(path) as infile:
            for line in infile:
                lines.append(line)
                
                if len(lines) == N:
                    verified = verify_data(contract, ''.join(lines))
                    #print(verified)
                    
                    if verified :
                         verified_count += 1
                    else:
                        failed_count += 1
                        print(f"Chunk -{chunk_index} is not verified: {lines}")
                        
                    lines = []    
                    total_count += N
                    chunk_index+=1
                    
                    
             
        if len(lines) > 0:
            verified = verify_data(contract, ''.join(lines))
            total_count += len(lines)
            if verified:
                verified_count += 1   
            else:
                failed_count += 1
                print(f"Chunk -{chunk_index} is not verified: {lines}")
                
            lines = []    
            total_count += N
            chunk_index+=1    
                
            
    
    return (total_count, verified_count, failed_count, total_count == verified_count)



if __name__ == "__main__":
    w3 = load_web3()
    contract =raw_contract(w3,'./abi.txt','./address.txt')
    #t = threading.Thread(target=animate)
    #t.start()

    output = verify_file(contract, '../app.log')
    done = True
    
    # printing results
    print("\r=======output========")
    print(f"Chunk Size={N}")
    
    print(f"total Lines={output[0]}")
    print(f"verified lines={output[1]}")
    print(f"failed lines={output[2]}")
    
    if output[3] is False:
        print(f"=======Log file is modified========")
    else:
        print(f"=======Log file is unchanged========")
