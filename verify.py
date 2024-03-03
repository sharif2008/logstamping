
from web3 import Web3
from utils import *
from web3_utils import *
import hashlib

done = False


def animate():
    for c in itertools.cycle(['|', '/', '-', '\\']):
        if done:
            break
        sys.stdout.write('\rVerifying ' + c)
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write('\rDone!     ')

def verify_data(logger, data):
    result = logger.functions.get(data).call()
    # print("Call with "+data+", Resut: " + str(result))
    return result


def verify_number(logger):
    count = -100
    while count <= 2:
        hash_object = hashlib.sha256(str(count).encode())
        hex_dig = hash_object.hexdigest()
        verify_data(logger, hex_dig)
        count += 1


def verify_file(logger, path):
    total_count = 0
    verified_count = 0
    failed_count = 0

    with open(path, "r") as file:
        for line_number, line in enumerate(file, 1):
            hash_object = hashlib.sha256(line.encode())
            hex_dig = hash_object.hexdigest()

            # checking each line
            verified = verify_data(logger, hex_dig)
            if verified is False:
               failed_count += 1
               print(f"Line {line_number} is not verified: {line}")
            else:
                verified_count += 1
            total_count += 1
    return (total_count, verified_count, failed_count, total_count == verified_count)



if __name__ == "__main__":
    w3 = load_web3()
    logger = load_contract(w3)
    t = threading.Thread(target=animate)
    t.start()

    output = verify_file(logger, 'app.log')
    done = True
    # printing results
    print("\r=======output========")
    print(f"total Lines={output[0]}")
    print(f"verified lines={output[1]}")
    print(f"failed lines={output[2]}")
    if output[3] is False:
        print(f"=======Log file is modified========")
    else:
        print(f"=======Log file is unchanged========")
