# there are two ways to add traces in your log messages
import logging 

# first one
# try:
#     list = [1, 2, 3]
#     val = list[4]
# except IndexError as e:
#     logging.error(e, exc_info=True)

# second one inludes importing traceback module
import traceback
try:
    list = [1, 2, 3]
    val = list[4]
except:
    logging.error(f"This error is {traceback.format_exc()}")  