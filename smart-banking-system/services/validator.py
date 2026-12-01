class BankingError(Exception):
    """Base exception for all banking system errors."""
    pass


class InvalidAmountError(BankingError):
    """Raised when an amount is non-numeric or <= 0."""
    pass


class DuplicateAccountError(BankingError):
    """Raised when attempting to create an account with an existing account number."""
    pass


class InvalidAccountTypeError(BankingError):
    """Raised when an unsupported account type is entered."""
    pass


class InsufficientFundsError(BankingError):
    """Raised when withdrawal violates minimum balance, overdraft, or daily limit."""
    pass


def validate_amount(amount):
    """Ensure amount is a valid number greater than zero. Returns float."""
    try:
        value = float(amount)
    except (ValueError, TypeError):
        raise InvalidAmountError("Error: Amount must be a valid number.")

    if value <= 0:
        raise InvalidAmountError("Error: Amount must be greater than Rs. 0.")
    return value


def validate_account_number(acc_no, existing_accounts):
    """Ensure account number is non-empty and unique."""
    if not acc_no or not str(acc_no).strip():
        raise BankingError("Error: Account number cannot be empty.")

    acc_no = str(acc_no).strip()
    if acc_no in existing_accounts:
        raise DuplicateAccountError(f"Error: Account '{acc_no}' already exists.")
    return acc_no


def validate_account_type(acc_type):
    """Ensure account type is either 'Savings' or 'Current'."""
    if not acc_type or not str(acc_type).strip():
        raise InvalidAccountTypeError("Error: Account type cannot be empty.")

    normalized = str(acc_type).strip().capitalize()
    if normalized not in ("Savings", "Current"):
        raise InvalidAccountTypeError(
            "Error: Invalid account type. Choose 'Savings' or 'Current'."
        )
    return normalized


def validate_customer_name(name):
    """Ensure customer name is not empty."""
    if not name or not str(name).strip():
        raise BankingError("Error: Customer name cannot be empty.")
    return str(name).strip()
