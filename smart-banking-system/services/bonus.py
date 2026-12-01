from datetime import date, datetime


class BonusFeatures:

    def __init__(self):
        # Stores configurable fees for account types
        self.fee_rules = {}

    # Configure transaction fee
    def configure_fee(self, account_type, fee_type, fee_value):

        account_type = account_type.strip().lower()

        if account_type not in ("savings", "current"):
            raise ValueError("Invalid account type.")

        if fee_type not in ("fixed", "percentage"):
            raise ValueError("Fee type must be fixed or percentage.")

        if (not isinstance(fee_value, (int, float))
                or isinstance(fee_value, bool)
                or fee_value < 0):
            raise ValueError("Fee must be a non-negative number.")

        if fee_type == "percentage" and fee_value > 100:
            raise ValueError("Percentage fee cannot exceed 100.")

        self.fee_rules[account_type] = {
            "type": fee_type,
            "value": float(fee_value)
        }

        return True

    # Calculate transaction fee
    def calculate_fee(self, account_type, amount):

        if (not isinstance(amount, (int, float))
                or isinstance(amount, bool)
                or amount <= 0):
            raise ValueError("Amount must be greater than zero.")

        account_type = account_type.strip().lower()

        rule = self.fee_rules.get(account_type)

        # No configured fee
        if rule is None:
            return 0.0

        if rule["type"] == "fixed":
            fee = rule["value"]
        else:
            fee = amount * rule["value"] / 100

        return round(fee, 2)

    # Convert transaction date into date object
    @staticmethod
    def get_transaction_date(transaction):

        transaction_date = transaction.get("date")

        if isinstance(transaction_date, datetime):
            return transaction_date.date()

        if isinstance(transaction_date, date):
            return transaction_date

        if isinstance(transaction_date, str):
            return date.fromisoformat(transaction_date[:10])

        return None

    # Generate daily transaction summary
    def daily_transaction_summary(self, transactions, summary_date=None):

        if summary_date is None:
            summary_date = date.today()

        elif isinstance(summary_date, str):
            summary_date = date.fromisoformat(summary_date)

        elif isinstance(summary_date, datetime):
            summary_date = summary_date.date()

        if not isinstance(summary_date, date):
            raise ValueError("Invalid summary date.")

        total_deposits = 0.0
        total_withdrawals = 0.0
        transaction_count = 0

        for transaction in transactions:

            # Ignore failed transactions
            if transaction.get("status", "SUCCESS").upper() != "SUCCESS":
                continue

            transaction_date = self.get_transaction_date(transaction)

            if transaction_date != summary_date:
                continue

            amount = transaction.get("amount")

            if (not isinstance(amount, (int, float))
                    or isinstance(amount, bool)
                    or amount <= 0):
                raise ValueError("Invalid transaction amount.")

            transaction_type = transaction.get("type", "").upper()

            if transaction_type == "DEPOSIT":
                total_deposits += amount

            elif transaction_type in ("WITHDRAWAL", "WITHDRAW"):
                total_withdrawals += amount

            else:
                continue

            transaction_count += 1

        total_amount = total_deposits + total_withdrawals

        return {
            "date": summary_date.isoformat(),
            "transaction_count": transaction_count,
            "total_deposits": round(total_deposits, 2),
            "total_withdrawals": round(total_withdrawals, 2),
            "total_amount": round(total_amount, 2)
        }

    # Display daily summary
    def display_daily_summary(self, transactions, summary_date=None):

        summary = self.daily_transaction_summary(
            transactions, summary_date
        )

        print("\n------ DAILY TRANSACTION SUMMARY ------")
        print("Date:", summary["date"])
        print("Total Transactions:", summary["transaction_count"])
        print("Total Deposits: Rs.", summary["total_deposits"])
        print("Total Withdrawals: Rs.", summary["total_withdrawals"])
        print("Total Transaction Amount: Rs.", summary["total_amount"])
        print("---------------------------------------")

        return summary
