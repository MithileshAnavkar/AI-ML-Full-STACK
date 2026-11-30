class InsufficientBalanceError(Exception):
    pass


balance = 1000
withdraw = 1500

try:
    if withdraw > balance:
        raise InsufficientBalanceError(
            "Insufficient account balance!"
        )

    balance -= withdraw
    print("Remaining balance:", balance)

except InsufficientBalanceError as e:
    print(e)