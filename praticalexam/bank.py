import sys

def deposit(balance, amount):
    return balance + amount

def withdraw(balance, amount):
    if amount <= balance:
        return balance - amount
    return balance


if __name__ == "__main__":
    
    if len(sys.argv) != 4:
        print("Usage: python bank.py <balance> <deposit> <withdraw>")
        sys.exit(1)

    balance = float(sys.argv[1])
    dep = float(sys.argv[2])
    wd = float(sys.argv[3])

    balance = deposit(balance, dep)
    balance = withdraw(balance, wd)

    print("Final Balance:", balance)
