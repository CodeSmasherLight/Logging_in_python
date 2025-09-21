# it is good to have a custom logger for better control over logging behavior
import logging

logger = logging.getLogger(__name__) # here name will be custom_logger instead of 'root'
logger.propagate = False # to prevent logging messages from being propagated to the root logger so now importing this custom logger in main.py will not print duplicate messages
logger.info("Custom logger initialized")