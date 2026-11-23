import logging

logging.basicConfig(
    filename="application.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger("Application")

logger.info("Application started.")
logger.warning("Low disk space detected.")
logger.error("Unable to process the request.")
logger.info("Application finished.")
