"""Transaction & History Engine (transaction.py) for NexVault.

Branch: feat/transactions
Responsibilities:
- Record successful transactions with unique reference ID, type, amount, and resulting balance.
- Guarantee failed or invalid transactions are never logged into history.
- Provide history retrieval, filtering, reference lookup, and formatted output.
"""

from datetime import datetime
import uuid


VALID_TYPES = ("DEPOSIT", "WITHDRAWAL")


class Transaction:
    """Represents a single successful financial transaction."""

    def __init__(self, txn_type, amount, resulting_balance, fee=0.0):
        kind = str(txn_type).strip().upper()
        if kind not in VALID_TYPES:
            raise ValueError("Transaction type must be 'DEPOSIT' or 'WITHDRAWAL'.")
        if amount <= 0:
            raise ValueError("Transaction amount must be greater than zero.")

        self.ref = uuid.uuid4().hex[:8].upper()
        self.txn_type = kind
        self.amount = float(amount)
        self.fee = float(fee)
        self.resulting_balance = float(resulting_balance)
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def signed_amount(self):
        return self.amount if self.txn_type == "DEPOSIT" else -self.amount

    def to_dict(self):
        return {
            "ref": self.ref,
            "timestamp": self.timestamp,
            "type": self.txn_type,
            "amount": self.amount,
            "fee": self.fee,
            "resulting_balance": self.resulting_balance,
        }

    def __str__(self):
        fee_text = f" | Fee: Rs. {self.fee:.2f}" if self.fee > 0 else ""
        return (
            f"{self.ref} | {self.timestamp} | {self.txn_type:<10} | "
            f"{self.signed_amount:+10.2f}{fee_text} -> Bal: Rs. {self.resulting_balance:.2f}"
        )


class TransactionHistory:
    """Manages transaction recording and history queries for an account."""

    def __init__(self):
        self._transactions = []

    @property
    def transactions(self):
        """Return a copy so callers cannot mutate history directly."""
        return list(self._transactions)

    def record(self, txn_type, amount, resulting_balance, fee=0.0, success=True):
        """Record a transaction ONLY if it succeeded; failed attempts are never logged."""
        if not success:
            return None
        txn = Transaction(txn_type, amount, resulting_balance, fee=fee)
        self._transactions.append(txn)
        return txn

    def get_history(self):
        return list(self._transactions)

    def mini_statement(self, limit=5):
        if limit <= 0:
            raise ValueError("Limit must be greater than zero.")
        return self._transactions[-limit:]

    def filter_by_type(self, txn_type):
        kind = str(txn_type).strip().upper()
        if kind not in VALID_TYPES:
            raise ValueError("Transaction type must be 'DEPOSIT' or 'WITHDRAWAL'.")
        return [t for t in self._transactions if t.txn_type == kind]

    def find_by_ref(self, ref_id):
        key = str(ref_id).strip().upper()
        for t in self._transactions:
            if t.ref == key:
                return t
        raise ValueError(f"Transaction reference '{key}' not found.")

    def summary(self):
        total_deposits = sum(t.amount for t in self._transactions if t.txn_type == "DEPOSIT")
        total_withdrawals = sum(t.amount for t in self._transactions if t.txn_type == "WITHDRAWAL")
        total_fees = sum(t.fee for t in self._transactions)
        return {
            "count": len(self._transactions),
            "total_deposits": total_deposits,
            "total_withdrawals": total_withdrawals,
            "total_fees": total_fees,
        }

    def format_history(self, account_no="N/A", entries=None):
        items = self._transactions if entries is None else entries
        if not items:
            return f"No transactions recorded for account {account_no}."
        lines = [f"--- Transaction History ({account_no}) ---"]
        lines.extend(str(t) for t in items)
        return "\n".join(lines)


if __name__ == "__main__":
    # Quick verification of valid recording and failed transaction exclusion
    history = TransactionHistory()

    t1 = history.record("DEPOSIT", 1500, 6500)
    t2 = history.record("WITHDRAWAL", 2000, 4500)

    # Failed transactions are never logged (either success=False or invalid input)
    failed = history.record("WITHDRAWAL", 99999, 4500, success=False)
    assert failed is None
    try:
        history.record("DEPOSIT", -100, 4500)
    except ValueError:
        pass

    assert len(history.get_history()) == 2
    assert history.find_by_ref(t1.ref) is t1
    assert history.summary()["count"] == 2
    print(history.format_history("A1001"))
    print("All transaction.py checks passed.")