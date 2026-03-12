import unittest
from bank_account import BankAccount

class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.acc = BankAccount("Royhan", 1000)

    def test_initialization(self):
        self.assertEqual(self.acc.owner, "Royhan")
        self.assertEqual(self.acc.get_balance(), 1000)

    def test_deposit_success(self):
        self.acc.deposit(500)
        self.assertEqual(self.acc.get_balance(), 1500)

    def test_deposit_error(self):
        with self.assertRaises(ValueError):
            self.acc.deposit(-100)

    def test_withdraw_success(self):
        self.acc.withdraw(400)
        self.assertEqual(self.acc.get_balance(), 600)

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.acc.withdraw(2000)

if __name__ == '__main__':
    unittest.main()