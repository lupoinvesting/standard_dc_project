import logging
import logging.config
from app.config import config

logging.config.fileConfig('logging.conf')

# create logger
logger = logging.getLogger('dcLogger')

# 'application' code
logger.debug('debug message')
logger.info(f"test value: {config.general.test}")
logger.warning('warn message')
logger.error('error message')
logger.critical('critical message')

