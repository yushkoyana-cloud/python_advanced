from typing import Union, Callable
from operator import sub, mul, truediv, add
import logging

OPERATORS = {
    '+': add,
    '-': sub,
    '*': mul,
    '/': truediv,
}

Numeric = Union[int, float]

def string_to_operator(value: str) -> Callable[[Numeric, Numeric], Numeric]:
    """
    Convert string to arithmetic function
    :param value: basic arithmetic function
    """
    logger = logging.getLogger('utils.string_to_operator')

    if not isinstance(value, str):
        error_msg = "wrong operator type"
        logger.error(f"{error_msg}: {value}")
        raise ValueError(error_msg)

    if value not in OPERATORS:
        error_msg = "wrong operator value"
        logger.error(f"{error_msg}: {value}")
        raise ValueError(error_msg)

    return OPERATORS[value]
