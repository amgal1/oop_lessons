import random

from account import BankAccount
from client import Client
from credit_account import CreditAccount
from exeptions import ThisAccountTypeAlreadyExistsError
from saving_account import SavingAccount


class Bank:
    ACCOUNT_TYPES = {
        "debit": BankAccount,
        "saving": SavingAccount,
        "credit": CreditAccount,
    }

    def __init__(self, name):
        self.name = name
        self._clients = {}

    @staticmethod
    def generate_account_number():
        return str(random.randint(10_000_000, 99_999_999))

    def find_client(self, client_name):
        return self._clients[client_name]

    def register_client(self, name):
        self._clients[name] = Client(name)

        account = BankAccount(
            number=self.generate_account_number(),
            owner=self._clients[name]
        )

        self._clients[name].add_account(account)

    def add_new_account_to_client(self, account_type, client_name):
        if account_type not in self.ACCOUNT_TYPES:
            raise ValueError(
                "Тип счета должен быть debit, saving или credit"
            )

        client = self.find_client(client_name)
        account_class = self.ACCOUNT_TYPES[account_type]

        for client_account in client.accounts:
            if type(client_account) is account_class:
                raise ThisAccountTypeAlreadyExistsError(account_type)

        account = account_class(
            number=self.generate_account_number(),
            owner=client,
            balance=0
        )

        client.add_account(account)

    def _find_account(self, account_number):
        for client in self._clients.values():
            for account in client.accounts:
                if account.number == account_number:
                    return account

        return None

    def transfer(self, from_account, to_account, amount):
        account1 = self._find_account(from_account)
        account2 = self._find_account(to_account)

        if account1 is None or account2 is None:
            raise ValueError("Счет не найден")

        account1.withdraw(amount)
        account2.deposit(amount)
