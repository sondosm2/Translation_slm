# # load logger from logging.ini file
# import logging 
# import logging.config
# logging.config.fileConfig('logging.ini', 
#                           disable_existing_loggers=False)
# LOGGER = logging.getLogger(__name__)




# load logger from python file to add a custom formatter 
# https://alexandra-zaharia.github.io/posts/make-your-own-custom-color-formatter-with-python-logging/
import logging
import os 
from logging.handlers import RotatingFileHandler
# from env import GLOBAL_CONFIG


class CustomFormatter(logging.Formatter):

    grey = '\x1b[38;21m'
    blue = '\x1b[38;5;39m'
    yellow = '\x1b[38;5;226m'
    red = '\x1b[38;5;196m'
    bold_red = '\x1b[31;1m'
    reset = '\x1b[0m'

    def __init__(self, fmt):
        super().__init__()
        self.fmt = fmt
        self.FORMATS = {
            logging.DEBUG: self.blue + self.fmt + self.reset,
            logging.INFO: self.grey + self.fmt + self.reset,
            logging.WARNING: self.yellow + self.fmt + self.reset,
            logging.ERROR: self.red + self.fmt + self.reset,
            logging.CRITICAL: self.bold_red + self.fmt + self.reset
        }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)


# Create custom logger logging all five levels
def get_custom_logger(name_):
    LOGGER = logging.getLogger(name_)
    LOGGER.setLevel(logging.DEBUG)
    
    # Define format for logs
    fmt = '%(asctime)s | %(levelname)s | %(name)s | %(lineno)d | %(message)s'

    # Create stdout handler for logging to the console (logs all five levels)
    stdout_handler = logging.StreamHandler()
    stdout_handler.setLevel(logging.DEBUG)
    stdout_handler.setFormatter(CustomFormatter(fmt))

    # Issue #16 : logs folder not found
    LOGS_DIR = "logs"
    if not os.path.exists(LOGS_DIR):
        os.makedirs(LOGS_DIR, mode=0o777, exist_ok=True)
    # Create file handler for logging to a file (logs all five levels)
    file_handler = RotatingFileHandler(f'{LOGS_DIR}/file.log', 'a', maxBytes=50*1024, backupCount=0, encoding=None, delay=0)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(fmt))

    # Add both handlers to the logger
    LOGGER.addHandler(stdout_handler)
    LOGGER.addHandler(file_handler)
    return LOGGER