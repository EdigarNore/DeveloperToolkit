import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger("MyApplication")

logger.debug("Application debugging started.")
logger.info("User logged in successfully.")
logger.warning("Disk space is running low.")
logger.error("Failed to save user data.")
logger.critical("Database connection has been lost.")
