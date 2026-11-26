from enum import Enum



'''
звичайний користувач — "user"

бухгалтер — "accountant"

менеджер — "manager"

адмін — "admin"

директор — "director"
'''



class UserRole(str, Enum):
    USER = "user"
    ACCOUNTANT = "accountant"
    MANAGER = "manager"
    ADMIN = "admin"
    DIRECTOR = "director"
    