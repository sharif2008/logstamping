from faker import Faker
import logging
import time
from utils import *

fake = Faker()
done=False

logging.basicConfig(filename='dummy.log', filemode='w',
                    format='%(asctime)s - %(levelname)s - %(message)s', level=logging.DEBUG)

def animate():
    for c in itertools.cycle(['|', '/', '-', '\\']):
        if done:
            break
        sys.stdout.write('\rWriting ' + c)
        sys.stdout.flush()
        time.sleep(0.1)
    sys.stdout.write('\rDone!     ')

def generate():
    for i in range(10000000):
        logging.debug(fake.text(max_nb_chars=80))
        logging.info(fake.text(max_nb_chars=80))
        logging.warning(fake.text(max_nb_chars=80))
        logging.error(fake.text(max_nb_chars=80))
        logging.critical(fake.text(max_nb_chars=80))
        time.sleep(1)
    
if __name__ == "__main__":
    t = threading.Thread(target=animate)  
    t.start()
    
    try:  
        generate()
    except KeyboardInterrupt:
        done=True
    
         
         
