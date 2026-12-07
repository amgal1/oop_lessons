from account import BankAccount
from credit_account import CreditAccount
from saving_account import SavingAccount
from exeptions import InvalidAmountError, BankError


class ATM:
    ACCOUNT_TYPES = {
        "debit": BankAccount,
        "saving": SavingAccount,
        "credit": CreditAccount,
    }

    def __init__(self, bank):
        self.bank = bank

    def show_accounts(self, client_name):
        client = self.bank.find_client(client_name)
        return client.accounts

    def _get_account(self, client_name, account_type):
        if not isinstance(client_name, str) or not client_name.strip():
            raise ValueError("Некорректное имя клиента")

        if not isinstance(account_type, str) or account_type not in self.ACCOUNT_TYPES:
            raise ValueError("Тип счета должен быть debit, saving или credit")

        try:
            client = self.bank.find_client(client_name)
        except KeyError:
            raise BankError(f"Клиент {client_name} не найден")

        expected_type = self.ACCOUNT_TYPES[account_type]

        for account in client.accounts:
            if type(account) is expected_type:
                return account

        raise BankError(
            f"У клиента {client_name} нет счета типа {account_type}"
        )

    @staticmethod
    def _validate_amount(amount):
        if (
            not isinstance(amount, (int, float))
            or isinstance(amount, bool)
            or amount <= 0
        ):
            raise InvalidAmountError(amount)

    def withdraw(self, client_name, account_type, amount):
        self._validate_amount(amount)
        account = self._get_account(client_name, account_type)
        account.withdraw(amount)
        return account.balance

    def deposit(self, client_name, account_type, amount):
        self._validate_amount(amount)
        account = self._get_account(client_name, account_type)
        account.deposit(amount)
        return account.balance
