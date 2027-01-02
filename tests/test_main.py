import unittest
from decimal import Decimal

from src.exception.AccountClosedError import AccountClosedError
from src.exception.AccountFrozenError import AccountFrozenError
from src.exception.InvalidOperationError import InvalidOperationError
from src.model.BankAccount import BankAccount
from src.model.UserData import UserData
from src.model.enum.AccountStatus import AccountStatus


def get_user_data() -> UserData:
    return UserData(
        1,
        "Ivan",
        "Ivanov",
        "ivanov@mail.ru",
    )


class BankAccountTest(unittest.TestCase):
    def test_active_account_deposit_and_withdraw_change_balance(self):
        user = get_user_data()
        account = BankAccount(user=user, status=AccountStatus.ACTIVE)

        account.deposit(100, user_id=user.user_id)
        account.withdraw(25, user_id=user.user_id)

        self.assertEqual(account.balance, Decimal("75"))


    def test_frozen_account_deposit_and_withdraw_change_balance(self):
        user = get_user_data()
        account = BankAccount(user=user, status=AccountStatus.FROZEN)

        with self.assertRaises(AccountFrozenError) as context:
            account.deposit(100, user_id=user.user_id)

        self.assertEqual(
            context.exception.message,
            "User account is frozen"
        )

        with self.assertRaises(AccountFrozenError) as context:
            account.withdraw(100, user_id=user.user_id)

        self.assertEqual(
            context.exception.message,
            "User account is frozen"
        )

    def test_rejects_invalid_status_assignment(self):
        user = get_user_data()
        account = BankAccount(user=user)

        with self.assertRaises(InvalidOperationError):
            account.status = "CLOSED"

        self.assertEqual(account.status, AccountStatus.ACTIVE)

    def test_closed_account_rejects_deposit_and_withdraw(self):
        user = get_user_data()
        account = BankAccount(user=user, status=AccountStatus.CLOSED)

        with self.assertRaises(AccountClosedError):
            account.deposit(100)

        with self.assertRaises(AccountClosedError):
            account.withdraw(25)

        self.assertEqual(account.balance, Decimal("0"))


