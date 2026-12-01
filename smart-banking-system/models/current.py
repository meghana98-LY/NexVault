
"""
NEXVAULT - SMART BANKING SYSTEM
Module: current.py

Developer: Current Account Developer

Responsibilities:
1. Inherit Account parent class.
2. Implement overdraft facility.
3. Validate withdrawal requests.
4. Update account balance.
5. Record successful transactions.
6. Generate transaction receipts.
7. Display account details.
8. Display transaction history.
"""

from datetime import datetime
from uuid import uuid4

from models.account import Account


class CurrentAccount(Account):
    """
    Current Account Class

    Inherits common account properties and methods
    from the Account parent class.

    Additional Feature:
    Allows customers to withdraw more than their
    current balance within an approved overdraft limit.
    """

    # Default overdraft limit
    DEFAULT_OVERDRAFT_LIMIT = 10000.00

    # ------------------------------------------------
    # SECTION 1: Constructor
    # ------------------------------------------------

    def __init__(
        self,
        account_number,
        customer_name,
        opening_balance,
        overdraft_limit=DEFAULT_OVERDRAFT_LIMIT
    ):
        """
        Initialize CurrentAccount.

        super() calls the parent Account constructor.
        """

        if isinstance(opening_balance, bool) or not isinstance(
            opening_balance, (int, float)
        ):
            raise ValueError("Opening balance must be numeric.")

        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        if isinstance(overdraft_limit, bool) or not isinstance(
            overdraft_limit, (int, float)
        ):
            raise ValueError("Overdraft limit must be numeric.")

        if overdraft_limit < 0:
            raise ValueError("Overdraft limit cannot be negative.")

        # Initialize common account properties
        super().__init__(
            account_number,
            customer_name,
            opening_balance
        )

        # Current account-specific property
        self.overdraft_limit = float(overdraft_limit)

        # Store successful transactions
        self.transaction_history = []

    # ------------------------------------------------
    # SECTION 2: Calculate Available Withdrawal Limit
    # ------------------------------------------------

    def get_available_withdrawal_limit(self):
        """
        Calculate maximum amount that can be withdrawn.

        Formula:
        Current Balance + Overdraft Limit
        """

        return round(self.balance + self.overdraft_limit, 2)

    # ------------------------------------------------
    # SECTION 3: Calculate Overdraft Used
    # ------------------------------------------------

    def get_overdraft_used(self):
        """
        Calculate the amount of overdraft utilized.

        If balance is negative, the negative balance
        represents the overdraft amount used.
        """

        return round(max(0, -self.balance), 2)

    # ------------------------------------------------
    # SECTION 4: Record Transactions
    # ------------------------------------------------

    def record_transaction(self, transaction_type, amount):
        """
        Record successful transactions.

        Failed transactions are not stored.
        """

        transaction = {
            "transaction_id": str(uuid4())[:8].upper(),
            "transaction_type": transaction_type,
            "amount": round(amount, 2),
            "balance_after_transaction": round(self.balance, 2),
            "date_time": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        self.transaction_history.append(transaction)

        return transaction

    # ------------------------------------------------
    # SECTION 5: Generate Transaction Receipt
    # ------------------------------------------------

    def generate_receipt(self, transaction):
        """
        Generate receipt after successful withdrawal.
        """

        print("\n===================================")
        print("       NEXVAULT BANK RECEIPT")
        print("===================================")

        print("Account Number :", self.account_number)
        print("Customer Name  :", self.customer_name)
        print("Transaction ID :", transaction["transaction_id"])
        print("Transaction    :", transaction["transaction_type"])

        print(
            "Amount         : Rs.",
            f'{transaction["amount"]:.2f}'
        )

        print(
            "Balance        : Rs.",
            f'{transaction["balance_after_transaction"]:.2f}'
        )

        print("Date & Time    :", transaction["date_time"])

        print("===================================")
        print("       TRANSACTION SUCCESSFUL")
        print("===================================\n")

    # ------------------------------------------------
    # SECTION 6: Withdraw Money
    # ------------------------------------------------

    def withdraw(self, amount):
        """
        Withdraw money from Current Account.

        Withdrawal Rules:
        1. Amount must be numeric.
        2. Amount must be greater than zero.
        3. Withdrawal cannot exceed balance + overdraft.
        4. Balance updates only after successful validation.
        5. Only successful transactions are recorded.
        6. Receipt is generated after successful withdrawal.
        """

        try:

            # Validate withdrawal amount
            if isinstance(amount, bool) or not isinstance(
                amount, (int, float)
            ):
                raise ValueError(
                    "Withdrawal amount must be numeric."
                )

            if amount <= 0:
                raise ValueError(
                    "Withdrawal amount must be greater than zero."
                )

            amount = round(float(amount), 2)

            # Calculate maximum permitted withdrawal
            maximum_withdrawal = (
                self.get_available_withdrawal_limit()
            )

            # Validate overdraft limit
            if amount > maximum_withdrawal:

                print("\nWithdrawal failed!")
                print("Reason: Overdraft limit exceeded.")

                print(
                    f"Current balance: Rs. {self.balance:.2f}"
                )

                print(
                    f"Overdraft limit: Rs. {self.overdraft_limit:.2f}"
                )

                print(
                    f"Maximum permitted withdrawal: "
                    f"Rs. {maximum_withdrawal:.2f}"
                )

                print("Please try a smaller amount.")

                return False

            # Deduct amount from account balance
            self.balance = round(self.balance - amount, 2)

            # Record successful transaction
            transaction = self.record_transaction(
                "WITHDRAWAL",
                amount
            )

            # Generate transaction receipt
            self.generate_receipt(transaction)

            return True

        except (ValueError, TypeError) as error:

            print("\nWithdrawal failed:", error)
            return False

        except Exception as error:

            print("\nUnexpected error occurred:", error)
            return False

    # ------------------------------------------------
    # SECTION 7: Display Account Details
    # ------------------------------------------------

    def display_account_details(self):
        """
        Display current account information,
        overdraft limit and overdraft utilization.
        """

        print("\n===================================")
        print("       CURRENT ACCOUNT DETAILS")
        print("===================================")

        print("Account Number       :", self.account_number)
        print("Customer Name        :", self.customer_name)

        print(
            "Current Balance      : Rs.",
            f"{self.balance:.2f}"
        )

        print(
            "Overdraft Limit      : Rs.",
            f"{self.overdraft_limit:.2f}"
        )

        print(
            "Overdraft Used       : Rs.",
            f"{self.get_overdraft_used():.2f}"
        )

        print(
            "Available Withdrawal : Rs.",
            f"{self.get_available_withdrawal_limit():.2f}"
        )

        print("===================================\n")

    # ------------------------------------------------
    # SECTION 8: View Transaction History
    # ------------------------------------------------

    def view_transaction_history(self):
        """
        Display all successful transactions
        performed through this current account.
        """

        print("\n===================================")
        print("       TRANSACTION HISTORY")
        print("===================================")

        if not self.transaction_history:
            print("No transactions available.")
            return

        for transaction in self.transaction_history:

            print("\nTransaction ID :",
                  transaction["transaction_id"])

            print("Type           :",
                  transaction["transaction_type"])

            print(
                "Amount         : Rs.",
                f'{transaction["amount"]:.2f}'
            )

            print(
                "Balance        : Rs.",
                f'{transaction["balance_after_transaction"]:.2f}'
            )

            print("Date & Time    :",
                  transaction["date_time"])

        print("\n===================================\n")
