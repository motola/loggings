import logging


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)  # Set the logging level to DEBUG to capture all messages

# Create formatter to format log messages
formatter = logging.Formatter(
    fmt='[{levelname} {asctime} {name}] {message}',
    style='{',
    datefmt="%H:%M:%S"
)

# Add a console handler to output logs to the console
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)


# Add a file handler to write logs to a file
file_handler = logging.FileHandler("app.log")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


logger.info("This is an info message")
logger.warning("This is a warning message")    
logger.error("This is an error message")
logger.debug("This is a debug message")  # This will not be shown by default
logger.critical("This is a critical message")
