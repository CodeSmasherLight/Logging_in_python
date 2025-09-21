import logging

logger = logging.getLogger(__name__)

# creating handlers here
stream_hr = logging.StreamHandler()
file_hr = logging.FileHandler('file.log')

# setting level and format for handlers
stream_hr.setLevel(logging.WARNING) # only warning and above messages will be printed to the console
file_hr.setLevel(logging.ERROR) # only error and above messages will be written to the file

formatter = logging.Formatter('%(name)s - %(levelname)s - %(message)s')

stream_hr.setFormatter(formatter)
file_hr.setFormatter(formatter)

logger.addHandler(stream_hr)
logger.addHandler(file_hr)

logger.warning("This is a warning")
logger.error("This is an error")