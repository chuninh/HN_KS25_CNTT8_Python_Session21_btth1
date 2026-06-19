"""
Custom exceptions for MoMo wallet system.
"""


class InvalidAmountError(Exception):
    """
    Raised when transaction amount is invalid.
    """
    pass


class InsufficientBalanceError(Exception):
    """
    Raised when balance is insufficient.
    """
    pass