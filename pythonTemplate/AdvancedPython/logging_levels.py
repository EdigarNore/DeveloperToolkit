import logging

logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s: %(message)s"
)

logging.debug("Debugging information")
logging.info("General application information")
logging.warning("Something unexpected happened")
logging.error("An operation failed")
logging.critical("The application has encountered a serious problem")
