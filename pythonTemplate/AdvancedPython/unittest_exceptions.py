import unittest


def withdraw_money(balance, amount):
    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive.")

    if amount > balance:
        raise ValueError("Insufficient funds.")

    return balance - amount


class TestWithdrawMoney(unittest.TestCase):

    def test_successful_withdrawal(self):
        self.assertEqual(withdraw_money(5000, 2000), 3000)

    def test_insufficient_funds(self):
        with self.assertRaises(ValueError):
            withdraw_money(1000, 2000)

    def test_negative_withdrawal(self):
        with self.assertRaises(ValueError):
            withdraw_money(5000, -500)

    def test_zero_withdrawal(self):
        with self.assertRaises(ValueError):
            withdraw_money(5000, 0)


if __name__ == "__main__":
    unittest.main()
