import pytest

from bank_account import BankAccount


def test_negative_initial_balance_raises_value_error():
    with pytest.raises(ValueError, match="Initial balance cannot be negative"):
        BankAccount(-100)


@pytest.mark.parametrize("amount", [0, -50])
def test_non_positive_deposit_raises_value_error(amount):
    account = BankAccount(100)

    with pytest.raises(ValueError, match="Deposit amount must be positive"):
        account.deposit(amount)


@pytest.mark.parametrize("amount", [0, -50])
def test_non_positive_withdrawal_raises_value_error(amount):
    account = BankAccount(100)

    with pytest.raises(ValueError, match="Withdrawal amount must be positive"):
        account.withdraw(amount)


def test_withdrawing_more_than_balance_raises_value_error():
    account = BankAccount(100)

    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(150)


@pytest.mark.parametrize("amount", [1,5,10,20,50,100,200,500,1000,5000])
def test_deposit_parametrized(amount):
    account=BankAccount(100)
    account.deposit(amount)
    assert account.balance() == 100 + amount
