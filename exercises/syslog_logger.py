import logging
import logging.handlers

logger = logging.getLogger('test')
logger.setLevel(logging.INFO)

handler = logging.handlers.SysLogHandler(address=('/dev/log'))
logger.addHandler(handler)

logger.critical("This is a CRITICAL test log")
logger.warning("This is a WARNING test log")
logger.error("This is an ERROR test log")
logger.info("This is an INFO test log")

print("Log messages have been sent to the syslog.")
