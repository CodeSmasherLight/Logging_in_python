import logging
import logging.config    

logging.config.fileConfig('custom.conf') # loading the configuration from custom.conf file

logger = logging.getLogger('myLogger') # getting the custom logger defined in the config file

logger.debug("This is a debug info")