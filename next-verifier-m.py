
from web3 import Web3
from utils import *
from web3_utils import *
import hashlib

done = False
N=20
NEXT_SIZE=10000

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

    #with open(path, "r") as file:
    print_str('Start of verification')
    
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
                
                if total_count%NEXT_SIZE==0:     
                    print_str('Line processed: '+ str(total_count))    
         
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
                
    print_str('End of verification')        
    
    return (total_count, verified_count, failed_count, total_count== verified_count*N)



if __name__ == "__main__":
    w3 = load_web3()
    contract = load_contract(w3)
    #t = threading.Thread(target=animate)
    #t.start()

    output = verify_file(contract, '/home/ubuntu/modified-14m.log')
    done = True
    
    # printing results
    print("\r=======output========")
    print(f"Chunk Size={N}")
    
    print(f"Total Lines #{output[0]}")
    print(f"Verified Chunk #{output[1]}")
    print(f"Failed Chunk #{output[2]}")
    
    if output[3] is True:
        print(f"=======Log file is unchanged========")
    else:
        print(f"=======Log file is modified========")
