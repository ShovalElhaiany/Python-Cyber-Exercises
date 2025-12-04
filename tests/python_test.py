class BankAccount:
    def __init__(self, id) :
        self.id = id
        self.balance = 0
    def withdraw(self, amount) :
        if self.balance >= amount and amount >= 0:
            self.balance -= amount
            return True
        return False
    def deposit(self, amount):
        if amount >= 0:
            self.balance += amount
            return True
        return False

# Exercise 1:
##########################################
import unittest


class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount(id=1)
        self.account.deposit(amount=100)

    def test_withdraw_success(self):
        result = self.account.withdraw(amount=50)
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 50)

    def test_withdraw_fail(self):
        result = self.account.withdraw(amount=200)
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 100)

    def test_deposit(self):
            result = self.account.deposit(amount=100)
            self.assertTrue(result)
            self.assertEqual(self.account.balance, 200)

    def test_negative_withdraw(self):
        result = self.account.withdraw(amount=-50)
        self.assertFalse(result)

    def test_negative_deposit(self):
        result = self.account.deposit(amount=-50)
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()

# Exercise 2:
##########################################
import pytest


@pytest.fixture
def account():
    account = BankAccount(id=1)
    account.deposit(amount=100)
    return account

def test_withdraw_success(account):
    result = account.withdraw(amount=50)
    assert result == True and account.balance == 50

def test_withdraw_fail(account):
    result = account.withdraw(amount=200)
    assert result == False and account.balance == 100

def test_deposit(account):
        result = account.deposit(amount=100)
        assert result == True and account.balance == 200

def test_negative_withdraw(account):
        result = account.withdraw(amount=-50)
        assert result == False

def test_negative_deposit(account):
        result = account.deposit(amount=-50)
        assert result == False
