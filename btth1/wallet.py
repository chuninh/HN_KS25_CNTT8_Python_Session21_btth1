"""
Wallet functions.
"""

import logging

from exceptions import InvalidAmountError
from exceptions import InsufficientBalanceError

balance = 0


def deposit(amount):
    """
    Deposit money into wallet.
    """
    global balance

    if amount <= 0:
        logging.error(
            "InvalidAmountError: Attempted to process %d VND.",
            amount
        )
        raise InvalidAmountError

    balance += amount

    logging.info(
        "Deposit successful: +%d VND. Current Balance: %d",
        amount,
        balance
    )


def transfer(phone_number, amount):
    """
    Transfer money.
    """
    global balance

    if amount <= 0:
        logging.error(
            "InvalidAmountError: Attempted to process %d VND.",
            amount
        )
        raise InvalidAmountError

    if amount > balance:
        logging.error(
            "InsufficientBalanceError: Attempted to transfer "
            "%d VND with balance %d VND.",
            amount,
            balance
        )
        raise InsufficientBalanceError

    if amount >= 10000000:
        logging.warning(
            "High value transaction detected: %d VND to %s",
            amount,
            phone_number
        )

    balance -= amount

    logging.info(
        "Transfer successful: -%d VND to %s. "
        "Current Balance: %d",
        amount,
        phone_number,
        balance
    )


def get_balance():
    """
    Return current balance.
    """
    logging.info(
        "Balance checked. Current Balance: %d",
        balance
    )

    return balance