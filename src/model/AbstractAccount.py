import uuid
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from typing import Optional

from src.exception.AccountClosedError import AccountClosedError
from src.exception.AccountFrozenError import AccountFrozenError
from src.exception.InvalidOperationError import InvalidOperationError
from src.model.enum.AccountStatus import AccountStatus
from src.model.enum.Currency import Currency
from src.model.UserData import UserData

@dataclass(init=False)
class AbstractAccount(ABC):
    user: UserData
    currency: Currency
    account_id: uuid.UUID = field(default_factory=uuid.uuid4)
    status: AccountStatus = AccountStatus.ACTIVE
    _balance: Decimal = field(default=Decimal("0"), repr=False)

    def __init__(self,
                 account_id: Optional[uuid.UUID],
                 user: Optional[UserData] = None,
                 balance=None,
                 status: AccountStatus = AccountStatus.ACTIVE):
        if not isinstance(user, UserData):
            raise InvalidOperationError("user must be an instance of UserData")
        self.user = user
        if account_id is None or account_id == "":
            self.account_id = uuid.uuid4()
        else:
            self.account_id = account_id
        self.status = status
        self._balance = balance
        self.__post_init__()

    def __post_init__(self):
        if not isinstance(self.account_id, uuid.UUID):
            raise InvalidOperationError("account_id must be UUID")
        if not isinstance(self.status, AccountStatus):
            raise InvalidOperationError("status must be an AccountStatus value")
        try:
            self._balance = Decimal(str(self._balance))
        except (InvalidOperation, ValueError, TypeError):
            raise InvalidOperationError("balance must be a valid number")
        if not self._balance.is_finite() or self._balance < 0:
            raise InvalidOperationError("balance must be finite and non-negative")

    def __str__(self):
        account_number = str(self.account_id)
        return (
            f"BankAccount("
            f"client={self.user.user_name} {self.user.user_surname}, "
            f"number=...{account_number[-4:]}, "
            f"status={self.status.name}, "
            f"balance={self.balance} {self.currency.value}"
            f")"
        )

    @property
    def balance(self) -> Decimal:
        return self._balance

    @abstractmethod
    def deposit(
        self,
        amount: float,
        user_id: int,
        currency: Currency | None = None,
    ):
        raise NotImplementedError

    @abstractmethod
    def withdraw(
        self,
        amount: float,
        user_id: int,
        currency: Currency | None = None,
    ):
        raise NotImplementedError

    @abstractmethod
    def get_account_info(self):
        raise NotImplementedError

    def validate_account_is_active(self):
        if self.status == AccountStatus.FROZEN:
            raise AccountFrozenError('User account is frozen')

        if self.status == AccountStatus.CLOSED:
            raise AccountClosedError('User account is closed')

    @staticmethod
    def validate_amount(amount) -> Decimal:
        try:
            amount = Decimal(str(amount))
        except (InvalidOperation, ValueError, TypeError):
            raise InvalidOperationError("amount must be a valid number")
        if not amount.is_finite() or amount <= 0:
            raise InvalidOperationError("amount must be greater than zero")
        return amount

    def validate_access(self, user_id: int):
        if user_id != self.user.user_id:
            raise InvalidOperationError("Invalid operation")
