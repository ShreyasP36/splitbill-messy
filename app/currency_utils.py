import re
from decimal import Decimal

from app.exceptions import InvalidRequestError

_RUPEE_AMOUNT = re.compile(r"[0-9]+\.[0-9]{2}\Z")


def parse_amount(value):
    if not isinstance(value, str):
        raise InvalidRequestError("amount")
    amount_text = value.strip()
    if _RUPEE_AMOUNT.fullmatch(amount_text) is None:
        raise InvalidRequestError("amount")
    amount = Decimal(amount_text)
    if amount <= 0:
        raise InvalidRequestError("amount")
    return amount


def format_amount(amount):
    return f"{amount:.2f}"
