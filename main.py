import logging

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s') # refer the line number 16

# logging module has only 5 levels of severity
# DEBUG, INFO, WARNING, ERROR, CRITICAL
logging.debug("Debugging information")
logging.info("Informational message")

# only messages with level WARNING and above(error and critical) will print to the console coz default level is WARNING
logging.warning("Warning message")
logging.error("Error message")
logging.critical("Critical issue")

# so to change the logging level, we use basicConfig method
# logging.basicConfig(level=logging.DEBUG) --> but it can be use only after import logging module so lets go to the top of the file

# importing custom logger
import custom_logger