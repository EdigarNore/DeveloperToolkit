import logging

# Create a custom logger
logger = logging.getLogger("StudentManagement")

# Set the logging level
logger.setLevel(logging.DEBUG)

# Create a console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)

# Define the log message format
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

# Attach the formatter to the handler
console_handler.setFormatter(formatter)

# Attach the handler to the logger
logger.addHandler(console_handler)

# Generate log messages
logger.debug("Student registration started.")
logger.info("Student registered successfully.")
logger.warning("Student marks are incomplete.")
logger.error("Student record could not be found.")
