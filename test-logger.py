from src.core.logger import JarvisLogger

logger = JarvisLogger().get_logger()

logger.info("Jarvis started successfully.")
logger.warning("This is a warning.")
logger.error("This is an error.")