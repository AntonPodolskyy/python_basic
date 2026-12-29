import unittest
from decimal import Decimal

from src.exception.AccountFrozenError import AccountFrozenError
from src.model.BankAccount import BankAccount
from src.model.UserData import UserData
from src.model.enum.AccountStatus import AccountStatus


class BankAccountTest(unittest.TestCase):
    def test_active_account_deposit_and_withdraw_change_balance(self):
        user = UserData(1, "Ivan", "Ivanov", "ivanov@mail.ru")
        account = BankAccount(user=user, status=AccountStatus.ACTIVE)

        account.deposit(100, user_id=user.user_id)
        account.withdraw(25, user_id=user.user_id)

        self.assertEqual(account.balance, Decimal("75"))


    def test_frozen_account_deposit_and_withdraw_change_balance(self):
        user = UserData(1, "Ivan", "Ivanov", "ivanov@mail.ru")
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

