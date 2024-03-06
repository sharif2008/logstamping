
from web3 import Web3
from utils import *
from web3_utils import *
import hashlib

done = False
N=20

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
                    print(verified)
                    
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
            if verified is False:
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
    contract = load_contract(w3)
    #t = threading.Thread(target=animate)
    #t.start()

    output = verify_file(contract, 'modified-20.txt')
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
