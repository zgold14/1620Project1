class Account:
    def __init__(self, acct_number:str, balance:float=0):
        self.__account_number = acct_number
        self.__account_balance = balance
        self.set_balance(balance)

    def deposit(self, amount:float)->bool:
        if amount > 0:
            self.__account_balance += amount
            return True
        return False

    def withdraw(self, amount:float)->bool:
        if (amount > 0) and (amount <= self.__account_balance):
            self.__account_balance -= amount
            return True
        return False

    def get_balance(self) -> float:
        return self.__account_balance

    def get_name(self)->str:
        return self.__account_number

    def set_balance(self, value:float):
        if value < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = value


class SavingAccount(Account):
    MINIMUM = 100
    RATE = 0.02

    def __init__(self, name:str, balance:float=MINIMUM, deposit_count:int=0):
        super().__init__(name, balance)
        self.__deposit_count = deposit_count

    def apply_interest(self) -> None:
        """
        applies interest to the balance when called
        """
        self.set_balance(self.get_balance() * (1 + SavingAccount.RATE))

    def savings_deposit(self, amount:float)->bool:
        """
        deposits money in the saving account and determines if interest needs to be added
        :param amount: amount to be deposited
        :return: boolean representing if the deposit could happen
        """
        is_true = super().deposit(amount)
        if is_true:
            self.__deposit_count += 1
            if self.__deposit_count % 5 == 0:
                self.apply_interest()
        return is_true

    def savings_withdraw(self, amount:float)->bool:
        """
        withdraws money from the savings account if valid
        :param amount: the amount to be withdrawn
        :return: boolean representing if the withdrawal could happen
        """
        if amount <= (self.get_balance() - SavingAccount.MINIMUM):
            return super().withdraw(amount)
        else:
            return False

    def set_balance(self, value:float) -> None:
        """
        checks if the balance is valid
        :param value: the amount to be checked
        :return: None
        """
        if value < SavingAccount.MINIMUM:
            super().set_balance(SavingAccount.MINIMUM)
        else:
            super().set_balance(value)

    def get_deposit_count(self) -> int:
        """
        gets the number of deposits made
        :return: integer representing number of deposits
        """
        return self.__deposit_count

    def __str__(self):
        return f'SAVING ACCOUNT: Account Name = {self.get_name()}, Account Balance = {self.get_balance():.2f}'

