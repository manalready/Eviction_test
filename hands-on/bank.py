"""
TASK: Create a BankAccount class.

Requirements:
1. Each account should have an owner name and a starting balance. (starting balance should not be zero or less than)
2. create a custom error to handle zero balance.
3. Provide a method to deposit money.
4. Provide a method to withdraw money (only if sufficient balance).
5. create a custom error to handle insufficient balance
6. Provide a method to check current balance.
7. provide a method for transfer from tosins account to daniella
8. create custom error to handle accounts that do not exists
9. Add proper error handling for invalid amounts, accounts and anything that might go wrong.

Example Usage:
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())  # 1300
"""

# Custom Errors - IMPLEMENT THESE
class InvalidBalanceError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class AccountDoesNotExistError(Exception):
    pass

class InvalidAmountError(Exception):
    pass

class InvalidAccountNameError(Exception):
    pass


class BankAccount:
    accounts = {}  

    def __init__(self, owner: str, initial_balance: float):
        
        if not isinstance(owner, str) or not owner.strip():
            raise InvalidAccountNameError("Owner name must be a non-empty string.")
        if not (isinstance(initial_balance, (int, float))):
            raise InvalidBalanceError("Initial balance must be a number greater than 0.")
        if initial_balance <= 0:
            raise InvalidBalanceError("Initial balance must be greater than 0.")

        self.owner = owner.strip()
        self._balance = float(initial_balance)

        if self.owner in BankAccount.accounts:
            raise InvalidAccountNameError(f"An account with owner '{self.owner}' already exists.")
        BankAccount.accounts[self.owner] = self

    def deposit(self, amount: float) -> float:

        if not isinstance(amount, (int, float)):
            raise InvalidAmountError("Deposit amount must be a number.")
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than 0.")
        self._balance += float(amount)
        return self._balance

    def withdraw(self, amount: float) -> float:

        if not isinstance(amount, (int, float)):
            raise InvalidAmountError("Withdrawal amount must be a number.")
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be greater than 0.")
        if amount > self._balance:
            raise InsufficientBalanceError("Insufficient balance for this withdrawal.")
        self._balance -= float(amount)
        return self._balance

    def get_balance(self) -> float:
        return float(self._balance)

    def get_owner(self) -> str:
        return self.owner

    @classmethod
    def transfer(cls, from_account: str, to_account: str, amount: float) -> bool:

        if not isinstance(amount, (int, float)):
            raise InvalidAmountError("Transfer amount must be a number.")
        if amount <= 0:
            raise InvalidAmountError("Transfer amount must be greater than 0.")

        if not isinstance(from_account, str) or from_account.strip() == "":
            raise AccountDoesNotExistError("from_account name must be a valid non-empty string.")
        if not isinstance(to_account, str) or to_account.strip() == "":
            raise AccountDoesNotExistError("to_account name must be a valid non-empty string.")

        from_name = from_account.strip()
        to_name = to_account.strip()

        if from_name not in cls.accounts:
            raise AccountDoesNotExistError(f"Account '{from_name}' does not exist.")
        if to_name not in cls.accounts:
            raise AccountDoesNotExistError(f"Account '{to_name}' does not exist.")

        sender = cls.accounts[from_name]
        receiver = cls.accounts[to_name]

        if amount > sender.get_balance():
            raise InsufficientBalanceError("Sender has insufficient balance for this transfer.")

        sender._balance -= float(amount)
        receiver._balance += float(amount)
        return True

    @classmethod
    def account_exists(cls, account_name: str) -> bool:
        if not isinstance(account_name, str):
            return False
        return account_name.strip() in cls.accounts

    @classmethod
    def get_all_accounts(cls) -> dict:
        return {name: acct.get_balance() for name, acct in cls.accounts.items()}

    def __repr__(self):
        return f"<BankAccount owner={self.owner!r} balance={self._balance:.2f}>"
    


if __name__ == "__main__":
    acc = BankAccount("Alice", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    print(acc.get_balance())