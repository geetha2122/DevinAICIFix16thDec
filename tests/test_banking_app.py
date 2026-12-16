from banking_app import BankAccount


def test_deposit_increases_balance():
    account = BankAccount(50)

    account.deposit(25)

    assert account.balance == 75


def test_partial_withdrawal_reduces_balance():
    account = BankAccount(100)

    account.withdraw(40)

    assert account.balance == 60


def test_can_withdraw_exact_balance():
    account = BankAccount(100)

    account.withdraw(100)

    assert account.balance == 0
