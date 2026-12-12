from decimal import Decimal

from app.models import transfer_payload


def _to_paise(amount):
    return int(Decimal(str(amount)) * 100)


def _shares_for(amount, participant_count):
    whole_rupees, paise = divmod(amount, 100)
    rupee_share, leftover_rupees = divmod(whole_rupees, participant_count)
    paise_share, leftover_paise = divmod(paise, participant_count)
    return [
        (rupee_share + (index < leftover_rupees)) * 100
        + paise_share
        + (index < leftover_paise)
        for index in range(participant_count)
    ]


def balances_for(expenses, members):
    balances = {member: 0 for member in members}
    for expense in expenses:
        amount = _to_paise(expense["amount"])
        participants = expense["participants"] or list(members)
        shares = _shares_for(amount, len(participants))
        balances[expense["payer"]] += amount
        for person, share in zip(participants, shares, strict=True):
            balances[person] -= share
    return balances


def settle(expenses, members):
    balances = balances_for(expenses, members)
    member_order = {member: index for index, member in enumerate(members)}
    debtors = sorted(
        ((-amount, name) for name, amount in balances.items() if amount < 0),
        key=lambda debtor: member_order[debtor[1]],
    )
    creditors = sorted(
        ((amount, name) for name, amount in balances.items() if amount > 0),
        key=lambda creditor: member_order[creditor[1]],
    )
    transfers = []
    i = 0
    j = 0
    while i < len(debtors) and j < len(creditors):
        owed, debtor = debtors[i]
        due, creditor = creditors[j]
        paid = min(owed, due)
        transfers.append(
            transfer_payload(debtor, creditor, f"{paid // 100}.{paid % 100:02d}")
        )
        owed -= paid
        due -= paid
        debtors[i] = (owed, debtor)
        creditors[j] = (due, creditor)
        if owed <= 0:
            i += 1
        if due <= 0:
            j += 1
    return transfers
