import sys

class BankAccount:
    def __init__(self, name, balance):
        self.name = name        
        self.balance = balance    

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount

    def show_balance(self):
        print(self.balance)


def main():
    accounts = {}

    while True:
        try:
            line = input().strip()
            if not line:
                continue
        except EOFError:
            break

        parts = line.split()
        command = parts[0]

        if command == "stop":
            break
        elif command == "create":
            name = parts[1]
            amount = int(parts[2])
            accounts[name] = BankAccount(name, amount)
        elif command == "deposit":
            name = parts[1]
            amount = int(parts[2])
            if name not in accounts:
                print("Account not found")
            else:
                accounts[name].deposit(amount)
        elif command == "withdraw":
            name = parts[1]
            amount = int(parts[2])
            if name not in accounts:
                print("Account not found")
            else:
                accounts[name].withdraw(amount)
        elif command == "balance":
            name = parts[1]
            if name not in accounts:
                print("Account not found")
            else:
                accounts[name].show_balance()

if __name__ == "__main__":
    main()