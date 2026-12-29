class BankAccount:
    def __init__(self, account_number: str, username: str):
        self.__account_number: str = account_number
        self.__username: str = username
        self.__balance: float = 0.0

    @property
    def balance(self) -> float:
        return self.__balance

    def _set_balance(self, balance) -> None:
        self.__balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise ValueError("You balance doesn't fulfill requested amount.")

        self._set_balance(self.__balance - amount)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit can only be made for Rs. more than 0")
        self._set_balance(self.__balance + amount)


class SavingsAccount(BankAccount):
    def __init__(self, interest_rate, account_number, username):
        self.__interest_rate = interest_rate
        super().__init__(account_number, username)

    def _set_interest_rate(self, rate):
        self.__interest_rate = rate

    def apply_interest(self):
        balance = self.balance
        interest = (self.__interest_rate / 100) * balance
        print(f"Interest: {interest} applied to balance: {balance}. New balance: {balance + interest}")
        self._set_balance(balance + interest)

    def withdraw(self, amount):
        remaining_balance: float = self.balance - amount
        if remaining_balance < 1000:
            raise ValueError("Minimum balance of Rs. 1,000 must remain after withdrawal")

        super().withdraw(amount)


b = BankAccount("00012", "harry")

savings = SavingsAccount(4.5, "00012", "harry")
savings.deposit(10000)
savings.apply_interest()
print(savings.balance)
