class Account:

    def __init__(self, account_number, holder_name, balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = balance

    # Get account balance
    def get_balance(self):
        return self.__balance

    # Deposit money
    def deposit(self, amount):

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Invalid deposit amount.")
            return False

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return False

        self.__balance += amount

        print("Deposit successful!")
        print("Deposited Amount: Rs.", amount)
        print("Current Balance: Rs.", self.__balance)

        return True

    # Withdraw money
    def withdraw(self, amount):

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            print("Invalid withdrawal amount.")
            return False

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return False

        if amount > self.__balance:
            print("Insufficient balance.")
            return False

        self.__balance -= amount

        print("Withdrawal successful!")
        return True

    # Generate account receipt
    def generate_receipt(self, transaction_type, amount):

        receipt = f"""
        -------- BANK RECEIPT --------
        Account Number : {self.account_number}
        Account Holder : {self.holder_name}
        Transaction    : {transaction_type}
        Amount         : Rs. {amount:.2f}
        Balance        : Rs. {self.__balance:.2f}
        ------------------------------
        """

        return receipt
