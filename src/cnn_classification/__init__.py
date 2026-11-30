import os 
import sys 
import logging 



loggin_str = "[sctime)s: % (levelname)s : %(module)s : %(message)]"

log_dir = "logs"

log_filepath = os.path.join(log_dir,"running_log.log")
os.makedirs(log_dir,exist_ok=True)


logging.basicConfig(
    level= logging.INFO,
    format= loggin_str,


    handlers=[
        logging.FileHandler(log_filepath),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger("cnnClassifierLogger")