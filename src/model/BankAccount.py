from src.exception.InsufficientFundsError import InsufficientFundsError
from src.exception.InvalidOperationError import InvalidOperationError
from src.model.AbstractAccount import AbstractAccount
from src.model.enum.AccountStatus import AccountStatus
from src.model.UserData import UserData
from src.model.enum.Currency import Currency


class BankAccount(AbstractAccount):

    def __init__(self, user: UserData, account_id=None, balance=0,
                 status: AccountStatus = AccountStatus.ACTIVE,
                 currency: Currency = Currency.RUB):
        if not isinstance(currency, Currency):
            raise InvalidOperationError("currency must be a Currency value")
        self.currency = currency
        super().__init__(
            account_id=account_id,
            user=user,
            balance=balance,
            status=status
        )

    def _validate_currency(self, currency: Currency):
        if currency != self.currency:
            raise InvalidOperationError(f"Account currency is {self.currency.value}")

    def deposit(
        self,
        amount: float,
        currency: Currency | None = None,
        user_id: int | None = None,
    ):
        self.validate_access(user_id)
        self.validate_account_is_active()
        actual_currency = self.currency if currency is None else currency
        self._validate_currency(actual_currency)
        self._balance += self.validate_amount(amount)

    def withdraw(
        self,
        amount: float,
        currency: Currency | None = None,
        user_id: int | None = None,
    ):
        self.validate_access(user_id)
        self.validate_account_is_active()
        actual_currency = self.currency if currency is None else currency
        self._validate_currency(actual_currency)
        amount = self.validate_amount(amount)
        if self._balance < amount:
            raise InsufficientFundsError("Insufficient funds on balance")
        self._balance -= amount

    def get_account_info(
            self,
            user_id: int | None = None
    ):
        self.validate_access(user_id)
        return {"account_id": str(self.account_id),
                "user": f"{self.user.user_name} {self.user.user_surname}",
                "status": self.status.name, "balance": self.balance,
                "currency": self.currency.value}
