
import unittest
from budget import Category, create_spend_chart


class TestBudgetApp(unittest.TestCase):

    def setUp(self):
        self.food = Category("Food")
        self.clothing = Category("Clothing")

    def test_deposit(self):
        self.food.deposit(100, "Initial deposit")
        self.assertEqual(
            self.food.ledger[0],
            {"amount": 100, "description": "Initial deposit"}
        )

    def test_deposit_default_description(self):
        self.food.deposit(100)
        self.assertEqual(self.food.ledger[0]["description"], "")

    def test_withdraw(self):
        self.food.deposit(100)
        self.food.withdraw(25, "Groceries")
        self.assertEqual(
            self.food.ledger[1],
            {"amount": -25, "description": "Groceries"}
        )

    def test_withdraw_default_description(self):
        self.food.deposit(100)
        self.food.withdraw(25)
        self.assertEqual(self.food.ledger[1]["description"], "")

    def test_withdraw_success(self):
        self.food.deposit(100)
        self.assertTrue(self.food.withdraw(25))

    def test_withdraw_failure(self):
        self.assertFalse(self.food.withdraw(25))

    def test_get_balance(self):
        self.food.deposit(900, "Deposit")
        self.food.withdraw(45.67, "Groceries")
        self.assertAlmostEqual(self.food.get_balance(), 854.33)

    def test_transfer_success(self):
        self.food.deposit(100)
        self.assertTrue(self.food.transfer(50, self.clothing))

    def test_transfer_source_ledger(self):
        self.food.deposit(100)
        self.food.transfer(50, self.clothing)
        self.assertEqual(
            self.food.ledger[1],
            {"amount": -50, "description": "Transfer to Clothing"}
        )

    def test_transfer_destination_ledger(self):
        self.food.deposit(100)
        self.food.transfer(50, self.clothing)
        self.assertEqual(
            self.clothing.ledger[0],
            {"amount": 50, "description": "Transfer from Food"}
        )

    def test_transfer_balances(self):
        self.food.deposit(100)
        self.food.transfer(40, self.clothing)
        self.assertEqual(self.food.get_balance(), 60)
        self.assertEqual(self.clothing.get_balance(), 40)

    def test_transfer_failure(self):
        self.assertFalse(self.food.transfer(50, self.clothing))

    def test_check_funds(self):
        self.food.deposit(100)
        self.assertTrue(self.food.check_funds(50))
        self.assertFalse(self.food.check_funds(150))

    def test_string_representation(self):
        self.food.deposit(100, "Deposit")
        self.assertIn("Food", str(self.food))
        self.assertIn("Total: 100.00", str(self.food))

    def test_spending_chart(self):
        self.food.deposit(1000)
        self.food.withdraw(100, "Groceries")

        self.clothing.deposit(500)
        self.clothing.withdraw(50, "Shoes")

        chart = create_spend_chart([self.food, self.clothing])

        self.assertIn("Percentage spent by category", chart)
        self.assertIn("100|", chart)
        self.assertIn("  0|", chart)
        self.assertIn("Food", chart)
        self.assertIn("Clothing", chart)

    def test_chart_has_no_trailing_newline(self):
        chart = create_spend_chart([self.food])
        self.assertFalse(chart.endswith("\n"))

    def test_budget_limit(self):
        self.food.set_budget(200)
        self.food.deposit(300)
        self.food.withdraw(75)
        self.assertEqual(self.food.get_remaining_budget(), 125)

    def test_budget_without_limit(self):
        self.assertIsNone(self.food.get_remaining_budget())

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            self.food.set_budget(-100)

    def test_transaction_history_copy(self):
        self.food.deposit(100)
        history = self.food.get_transactions()
        history.clear()
        self.assertEqual(len(self.food.ledger), 1)


if __name__ == "__main__":
    unittest.main()
