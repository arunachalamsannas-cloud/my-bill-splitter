"""Core logic for splitting shared expenses."""
from collections import defaultdict


def split_equal(total, people):
    if not people:
        raise ValueError("Cannot split a bill with an empty list of people.")
    share = round(total / len(people), 2)
    return {person: share for person in people}


def balances(expenses):
    """expenses: list of dicts like {"paid_by": "Asha", "amount": 900, "split_between": ["Asha", "Ravi"]}"""
    balance = defaultdict(float)
    for expense in expenses:
        split_between = expense.get("split_between", [])
        if not split_between:
            raise ValueError("Each expense must be split between at least one person.")
        
        shares = split_equal(expense["amount"], split_between)
        balance[expense["paid_by"]] += expense["amount"]
        for person, share in shares.items():
            balance[person] -= share
    return {person: round(amount, 2) for person, amount in balance.items()}


def settle_up(expenses):
    bal = balances(expenses)
    owes = sorted([(p, -a) for p, a in bal.items() if a < 0], key=lambda x: -x[1])
    gets = sorted([(p, a) for p, a in bal.items() if a > 0], key=lambda x: -x[1])

    payments = []
    i = j = 0
    while i < len(owes) and j < len(gets):
        debtor, debt = owes[i]
        creditor, credit = gets[j]
        amount = round(min(debt, credit), 2)
        payments.append((debtor, creditor, amount))
        owes[i] = (debtor, debt - amount)
        gets[j] = (creditor, credit - amount)
        if owes[i][1] < 0.01:
            i += 1
        if gets[j][1] < 0.01:
            j += 1
            
    return payments
