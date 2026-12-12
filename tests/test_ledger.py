import pytest

import app.ledger as ledger


def test_ledger_rejects_an_unbalanced_share_allocation(monkeypatch):
    monkeypatch.setattr(
        ledger,
        "_shares",
        lambda _journal, _total, participants: [0 for _ in participants],
    )
    expenses = [
        {"payer": "Asha", "amount": "1.00", "participants": ["Dev"]}
    ]

    with pytest.raises(RuntimeError, match="ledger does not balance"):
        ledger.net_balances(expenses)
