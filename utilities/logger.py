import logging
import os


def get_logger(name):

    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    if not logger.handlers:

        # Create logs directory if it doesn't exist
        os.makedirs("logs", exist_ok=True)

        # Display logs in terminal
        console_handler = logging.StreamHandler()

        # Save logs in a file
        file_handler = logging.FileHandler(
            "logs/test_execution.log",
            mode="a"
        )

        # Define log format
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # Attach handlers
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger