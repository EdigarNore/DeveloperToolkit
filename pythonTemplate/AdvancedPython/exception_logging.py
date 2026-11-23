import logging

logging.basicConfig(
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("ErrorHandler")

def divide_numbers(a, b):
    try:
        result = a / b
        return result

    except ZeroDivisionError:
        logger.exception("Cannot divide a number by zero.")
        return None

    except Exception:
        logger.exception("An unexpected error occurred.")
        return None


print(divide_numbers(10, 2))
print(divide_numbers(10, 0))
