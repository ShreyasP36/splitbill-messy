from app.settlement_engine import settle


def test_leftover_rupee_goes_to_earlier_participant():
    expenses = [
        {
            "payer": "Asha",
            "amount": "100.00",
            "participants": ["Dev", "Rhea", "Asha"],
        }
    ]

    assert settle(expenses, ["Dev", "Rhea", "Asha"]) == [
        {"from": "Dev", "to": "Asha", "amount": "34.00"},
        {"from": "Rhea", "to": "Asha", "amount": "33.00"},
    ]


def test_leftover_rupee_can_go_to_the_payer():
    expenses = [
        {
            "payer": "Asha",
            "amount": "100.00",
            "participants": ["Asha", "Dev", "Rhea"],
        }
    ]

    assert settle(expenses, ["Asha", "Dev", "Rhea"]) == [
        {"from": "Dev", "to": "Asha", "amount": "33.00"},
        {"from": "Rhea", "to": "Asha", "amount": "33.00"},
    ]


def test_expense_for_only_the_payer_creates_no_transfer():
    expenses = [{"payer": "Asha", "amount": "50.00", "participants": ["Asha"]}]

    assert settle(expenses, ["Asha", "Dev"]) == []


def test_sub_rupee_dust_stays_with_earliest_participant():
    expenses = [{"payer": "Asha", "amount": "10.50", "participants": ["Asha", "Dev"]}]

    assert settle(expenses, ["Asha", "Dev"]) == [
        {"from": "Dev", "to": "Asha", "amount": "5.00"}
    ]
