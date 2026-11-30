
class InsufficientBalanceError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


balance = 10000

print("================================")
print("       WELCOME TO ATM")
print("================================")

try:
    amount = float(input("Enter withdrawal amount: ₹"))

    # Validate withdrawal amount
    if amount <= 0:
        raise InvalidAmountError(
            "Amount must be greater than zero!"
        )

    # Check account balance
    if amount > balance:
        raise InsufficientBalanceError(
            "Insufficient account balance!"
        )

    # Withdraw money
    balance -= amount

    print("\nWithdrawal successful!")
    print("Withdrawn amount: ₹", amount)
    print("Remaining balance: ₹", balance)

except ValueError:
    print("Error: Please enter a valid number!")

except InvalidAmountError as e:
    print("Invalid Amount:", e)

except InsufficientBalanceError as e:
    print("Transaction Failed:", e)

finally:
    print("\nThank you for using our ATM!")
    print("================================")
