"""SavingsAccount module (savings.py) for NexVault.

Responsibilities:
- Inherit from the base Account class.
- Enforce a minimum balance of Rs. 1,000.00 on opening and after withdrawals.
- Enforce a daily cash-withdrawal limit of Rs. 10,000.00.
"""

from account import Account


class SavingsAccount(Account):
    """Savings account with minimum balance and daily withdrawal limit rules."""

    MIN_BALANCE = 1000.0
    DAILY_LIMIT = 10000.0

    def __init__(self, acc_no, name, opening_balance):
        if opening_balance < self.MIN_BALANCE:
            raise ValueError(
                f"Opening balance for Savings account must be at least Rs. {self.MIN_BALANCE:,.2f}."
            )
        super().__init__(acc_no, name, opening_balance)
        self.withdrawn_today = 0.0

    def remaining_daily_limit(self):
        """Return how much more can be withdrawn today within the daily limit."""
        return max(0.0, self.DAILY_LIMIT - self.withdrawn_today)

    def _check_withdraw(self, amt):
        """Validate savings-specific withdrawal rules before balance is updated."""
        if amt <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self._balance - amt < self.MIN_BALANCE:
            raise ValueError(
                f"Minimum balance of Rs. {self.MIN_BALANCE:,.2f} must be maintained."
            )
        if self.withdrawn_today + amt > self.DAILY_LIMIT:
            raise ValueError(
                f"Daily withdrawal limit of Rs. {self.DAILY_LIMIT:,.2f} exceeded."
            )

    def withdraw(self, amt):
        """Withdraw funds if rules pass, then update the daily withdrawal tracker."""
        txn = super().withdraw(amt)
        self.withdrawn_today += amt
        return txn