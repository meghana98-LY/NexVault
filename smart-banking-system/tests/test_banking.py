
from decimal import Decimal, InvalidOperation
from datetime import date, datetime
from uuid import uuid4


# ==============================
# TRANSACTION CLASS
# ==============================

class Transaction:
    def __init__(self, transaction_type, amount, balance):
        self.reference = str(uuid4())[:8].upper()
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance = balance
        self.time = datetime.now()

    def display_receipt(self):
        print("\n========== TRANSACTION RECEIPT ==========")
        print("Reference ID :", self.reference)
        print("Type         :", self.transaction_type)
        print("Amount       : Rs.", self.amount)
        print("Balance      : Rs.", self.balance)
        print("Date & Time  :", self.time)
        print("=========================================")


# ==============================
# BASE ACCOUNT CLASS
# ==============================

class Account:

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self._balance = balance
        self.transactions = []

    def get_balance(self):
        return self._balance

    def record_transaction(self, transaction_type, amount):
        transaction = Transaction(
            transaction_type, amount, self._balance
        )
        self.transactions.append(transaction)
        transaction.display_receipt()

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        self._balance += amount

        self.record_transaction("DEPOSIT", amount)

        print("Deposit successful!")

    def withdraw(self, amount):
        raise NotImplementedError(
            "Withdrawal must be implemented by subclasses."
        )

    def show_history(self):
        print("\n========== TRANSACTION HISTORY ==========")

        if not self.transactions:
            print("No transactions available.")
            return

        for t in self.transactions:
            print(
                f"{t.time} | {t.transaction_type} "
                f"| Rs. {t.amount} | Balance: Rs. {t.balance} "
                f"| Ref: {t.reference}"
            )

    def show_summary(self):
        print("\n========== ACCOUNT SUMMARY ==========")
        print("Account Number :", self.acc_no)
        print("Customer Name  :", self.name)
        print("Account Type   :", self.__class__.__name__)
        print("Balance        : Rs.", self._balance)


# ==============================
# SAVINGS ACCOUNT CLASS
# ==============================

class SavingsAccount(Account):

    MIN_BALANCE = Decimal("1000")
    DAILY_LIMIT = Decimal("10000")

    def __init__(self, acc_no, name, balance):
        super().__init__(acc_no, name, balance)
        self.daily_withdrawals = {}

    def withdraw(self, amount, fee=Decimal("0")):

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        today = date.today()

        withdrawn_today = self.daily_withdrawals.get(
            today, Decimal("0")
        )

        if withdrawn_today + amount > self.DAILY_LIMIT:
            raise ValueError("Daily withdrawal limit exceeded.")

        if self._balance - amount - fee < self.MIN_BALANCE:
            raise ValueError(
                "Insufficient funds! Minimum balance of Rs.1000 "
                "must be maintained."
            )

        self._balance -= amount + fee

        self.daily_withdrawals[today] = withdrawn_today + amount

        self.record_transaction("WITHDRAWAL", amount)

        if fee > 0:
            self.record_transaction("TRANSACTION FEE", fee)

        print("Withdrawal successful!")


# ==============================
# CURRENT ACCOUNT CLASS
# ==============================

class CurrentAccount(Account):

    def __init__(self, acc_no, name, balance,
                 overdraft_limit=Decimal("0")):
        super().__init__(acc_no, name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount, fee=Decimal("0")):

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if self._balance - amount - fee < -self.overdraft_limit:
            raise ValueError(
                "Insufficient funds! Overdraft limit exceeded."
            )

        self._balance -= amount + fee

        self.record_transaction("WITHDRAWAL", amount)

        if fee > 0:
            self.record_transaction("TRANSACTION FEE", fee)

        print("Withdrawal successful!")


# ==============================
# BANK MANAGEMENT CLASS
# ==============================

class Bank:

    def __init__(self):
        self.accounts = {}

        # Configure overdraft and transaction fees here.
        self.overdraft_limit = Decimal("5000")

        # Fee charged on successful withdrawals.
        # Set a fee to zero if no fee is required.
        self.transaction_fees = {
            "SavingsAccount": Decimal("0"),
            "CurrentAccount": Decimal("0")
        }

    def create_account(self, acc_no, name, acc_type, balance):

        if not acc_no.strip() or not name.strip():
            raise ValueError("Account number and name are required.")

        if acc_no in self.accounts:
            raise ValueError("Account number already exists.")

        if balance <= 0:
            raise ValueError("Opening balance must be greater than zero.")

        if acc_type.lower() == "savings":
            account = SavingsAccount(acc_no, name, balance)

        elif acc_type.lower() == "current":
            account = CurrentAccount(
                acc_no, name, balance, self.overdraft_limit
            )

        else:
            raise ValueError("Invalid account type.")

        self.accounts[acc_no] = account

        print("\nAccount created successfully!")

    def find_account(self, acc_no):

        if acc_no not in self.accounts:
            raise ValueError("Account not found.")

        return self.accounts[acc_no]

    def deposit_money(self, acc_no, amount):
        account = self.find_account(acc_no)
        account.deposit(amount)

    def withdraw_money(self, acc_no, amount):
        account = self.find_account(acc_no)

        fee = self.transaction_fees[
            account.__class__.__name__
        ]

        account.withdraw(amount, fee)

    def check_balance(self, acc_no):
        account = self.find_account(acc_no)
        account.show_summary()

    def transaction_history(self, acc_no):
        account = self.find_account(acc_no)
        account.show_history()


# ==============================
# INPUT VALIDATION
# ==============================

def get_amount(message):

    try:
        amount = Decimal(input(message))

        if not amount.is_finite():
            raise ValueError("Amount must be a finite number.")

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if amount.as_tuple().exponent < -2:
            raise ValueError("Maximum two decimal places are allowed.")

        return amount

    except InvalidOperation:
        raise ValueError("Please enter a valid numeric amount.")


# ==============================
# MAIN PROGRAM
# ==============================

def main():

    bank = Bank()

    while True:

        print("\n========== SMART BANKING SYSTEM ==========")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Exit")

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":

                acc_no = input("Enter Account Number: ").strip()
                name = input("Enter Customer Name: ").strip()
                acc_type = input(
                    "Enter Account Type (Savings/Current): "
                ).strip()

                balance = get_amount("Enter Opening Balance: Rs. ")

                bank.create_account(
                    acc_no, name, acc_type, balance
                )

            elif choice == "2":

                acc_no = input("Enter Account Number: ").strip()
                amount = get_amount("Enter Deposit Amount: Rs. ")

                bank.deposit_money(acc_no, amount)

            elif choice == "3":

                acc_no = input("Enter Account Number: ").strip()
                amount = get_amount("Enter Withdrawal Amount: Rs. ")

                bank.withdraw_money(acc_no, amount)

            elif choice == "4":

                acc_no = input("Enter Account Number: ").strip()
                bank.check_balance(acc_no)

            elif choice == "5":

                acc_no = input("Enter Account Number: ").strip()
                bank.transaction_history(acc_no)

            elif choice == "6":

                print("Thank you for using Smart Banking System!")
                break

            else:
                print("Invalid menu option. Please try again.")

        except ValueError as error:
            print("ERROR:", error)

        except Exception as error:
            print("Unexpected error:", error)


if __name__ == "__main__":
    main()
