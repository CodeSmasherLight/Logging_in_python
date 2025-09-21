import logging
from logging.handlers import RotatingFileHandler # it rotate log files when they reach a certain size
from logging.handlers import TimedRotatingFileHandler # it rotate log files at certain timed intervals
import time


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# handler = RotatingFileHandler('app.log', maxBytes=2000, backupCount=5) # it will create a new log file when the current log file reaches 2000 bytes, and it will keep 5 backup files
# logger.addHandler(handler)


# s - seconds, m - minutes, h - hours, d - days, w0 - w6 (0=Monday), midnight
handler = TimedRotatingFileHandler('timed_logging.log', when='s', interval=5, backupCount=5)
logger.addHandler(handler)

for i in range(10): # since range is 10, it will create 10 log files but only latest 5 will be kept due to backupCount=5, previous interval log files will be deleted
    logger.info(f"This is a log message")
    time.sleep(5)