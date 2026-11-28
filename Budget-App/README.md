
# Budget App

A Python budget management application that tracks deposits, withdrawals,
transfers, category balances, and spending percentages.

## Features

### Original Budget App features
- Create spending categories.
- Deposit money into categories.
- Withdraw money from categories.
- Check category balances.
- Transfer money between categories.
- View formatted transaction ledgers.
- Generate a spending percentage chart.

### Additional features
- Set optional budget limits for categories.
- Calculate remaining budgets.
- View total spending by category.
- View transaction history.
- Run automated unit tests.
- Use an interactive command-line menu.

## Project Structure

```text
Budget-App/
├── budget.py
├── main.py
├── tests.py
└── README.md
```

## Requirements

- Python 3.8 or newer
- No external packages required

## Run the Application

```bash
python main.py
```

## Run Tests

```bash
python -m unittest -v
```

## Example

```python
from budget import Category, create_spend_chart

food = Category("Food")
clothing = Category("Clothing")

food.deposit(1000, "Initial deposit")
food.withdraw(100, "Groceries")
food.transfer(50, clothing)

print(food)
print(create_spend_chart([food, clothing]))
```

## Concepts Practiced

- Object-oriented programming
- Classes and objects
- Instance attributes and methods
- Lists and dictionaries
- Functions
- Loops and conditionals
- String formatting
- Unit testing

## Author

Kura Lemma

GitHub: https://github.com/kura458
