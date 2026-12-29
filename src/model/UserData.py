from dataclasses import dataclass


@dataclass
class UserData:
    user_id: int
    user_name: str
    user_surname: str
    user_email: str