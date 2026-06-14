import logging
import os
# from src.config.settings import (
#     LOG_DIR,
#     App_log_file_path,
#     Error_log_file_path,
#     Access_log_file_path,
#     Preprocessing_log_file_path
# )

from src.config.settings import (
    LOG_DIR,
    APP_LOG,
    ERROR_LOG,
    ACCESS_LOG,
    PREPROCESSING_LOG
)
# Ensure the logs directory exists
os.makedirs(LOG_DIR, exist_ok=True)

# Reusable function that builds a handler for a given file path
def create_file_handler(file_path, level=logging.INFO):
    handler = logging.FileHandler(file_path, encoding="utf-8")
    handler.setLevel(level)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(module)s | %(message)s"
    )
    handler.setFormatter(formatter)
    return handler

# Terminal handler — shows logs in VS Code terminal while developing
def create_stream_handler(level=logging.INFO):
    handler = logging.StreamHandler()
    handler.setLevel(level)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(module)s | %(message)s"
    )
    handler.setFormatter(formatter)
    return handler

# App logger — general events
app_logger = logging.getLogger("app_logger")
app_logger.setLevel(logging.INFO)
app_logger.addHandler(create_file_handler(APP_LOG))
app_logger.addHandler(create_stream_handler())

# Error logger — only errors and exceptions
error_logger = logging.getLogger("error_logger")
error_logger.setLevel(logging.ERROR)
error_logger.addHandler(create_file_handler(ERROR_LOG, logging.ERROR))
error_logger.addHandler(create_stream_handler(logging.ERROR))

# Access logger — every incoming request
access_logger = logging.getLogger("access_logger")
access_logger.setLevel(logging.INFO)
access_logger.addHandler(create_file_handler(ACCESS_LOG))

# Preprocessing logger — NLP pipeline events
preprocessing_logger = logging.getLogger("preprocessing_logger")
preprocessing_logger.setLevel(logging.INFO)
preprocessing_logger.addHandler(create_file_handler(PREPROCESSING_LOG))

