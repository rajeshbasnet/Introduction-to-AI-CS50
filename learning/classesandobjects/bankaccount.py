class BankAccount:
    bank_name = "Nepal Bank"  # class attribute

    # instance attributes
    __account_number: str
    __owner: str
    __balance: float

    def __init__(self, owner, account_number):
        self.__account_number = account_number
        self.__owner = owner
        self.__balance = 0.0


    def deposit(self, amount) -> bool:
        self.__balance += amount
        return True

    def withdraw(self, amount) -> bool:
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self.__account_number

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, owner: str):
        if not owner.strip():
            raise ValueError("Owner cannot be empty")
        self.__owner = owner


account = BankAccount("Ram Karki", "00000001RK")
account.deposit(50000)
account.owner = "Rajesh"
print(account.owner)
