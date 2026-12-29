from src.model.BankAccount import BankAccount
from src.model.UserData import UserData
from src.model.enum.AccountStatus import AccountStatus

user = UserData(1, 'Ivan', 'Ivanov', 'ivanov@mail.ru')
active_account = BankAccount(user=user, status=AccountStatus.ACTIVE)
active_account.deposit(100, user_id=user.user_id)
active_account.withdraw(25, user_id=user.user_id)
print(active_account.get_account_info(user.user_id))

frozen_account = BankAccount(user=user, status=AccountStatus.FROZEN)
try:
    frozen_account.deposit(100, user_id=user.user_id)
except Exception as error:
    print(type(error).__name__, error)
