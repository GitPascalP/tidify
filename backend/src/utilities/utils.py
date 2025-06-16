import logging

from utilities.constants import GLOBAL_LOGLEVEL
from utilities.setup_logger import setup_logger

setup_logger(log_level=GLOBAL_LOGLEVEL)
logger = logging.getLogger(__name__)


def convert_string(input: str) -> str:
    input = input.lower()
    return input.replace(" ", "_").replace("-", "_")
