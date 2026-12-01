# NexVault — Smart Banking & ATM Transaction Management System

> **POD 2 Activity · Team Number 1 · Activity 1**  
> **Date:** 01 December 2026

NexVault is a modular, object-oriented command-line banking system built in Python to replace manual bank counter registers. It manages Savings and Current accounts, enforces domain constraints (minimum balance, daily withdrawal limits, and overdraft rules), generates transaction receipts with unique reference IDs, and ensures failed operations are never logged.

---

## Team Member Details & Roles

| # | Full Name of Team Member | Department | Role / Responsibility |
| :-: | :--- | :--- | :--- |
| 1 | **Rayan Khan** | CSE (AIML) | Team Lead |
| 2 | **Meghana** | CSE | Integrator |
| 3 | **Sathvik / Jaydeep** | CSE / ISE | Bonus Feature Developer / QA Tester |
| 4 | **Jhankar C** | AIML | Base Class Architect |
| 5 | **Nagashri Narayan Upadhya** | ISE | Transactions & History Engine |
| 6 | **Tejaswini B** | AIDS | Savings Account Developer |
| 7 | **Sucharitha N** | AIDS | Current Account Developer |
| 8 | **Ashwini K S** | ISE | Transactions & History Engineer |
| 9 | **Ram Bhatt** | ISE | Input Validation & Exception Engineer |
| 10 | **Namith Nayak K** | CSE | QA Tester & Documentation |
| 11 | **Pooja Shree** | CSE | Documentation |

---

## Activity Scenario & Functional Requirements

A local bank is transitioning from paper ledgers to an automated CLI banking system. Customers can open and operate **Savings** or **Current** accounts with strict rule enforcement and full auditability:

- **OOP Design:** `Account` base class with encapsulated balance state, extended via inheritance by `SavingsAccount` and `CurrentAccount`.
- **Core Banking Operations:** Account creation, deposits, cash withdrawals, balance enquiry, account summary, and transaction history lookup.
- **Transaction Auditability:** Every successful operation is assigned a unique reference ID, type (`DEPOSIT` / `WITHDRAWAL`), amount, and resulting balance, accompanied by a formatted receipt.
- **Failure Isolation:** Rejected or invalid transactions never modify account balances and are never recorded in transaction history.

---

## Architecture & Module Map

```mermaid
classDiagram
    class Account {
        +account_number
        +holder_name
        -__balance
        +deposit(amount)
        +withdraw(amount)
        +get_balance()
        +generate_receipt(type, amount)
    }
    class SavingsAccount {
        +MIN_BALANCE = 1000.0
        +DAILY_LIMIT = 10000.0
        +withdrawn_today
        +remaining_daily_limit()
        +withdraw(amount)
    }
    class CurrentAccount {
        +DEFAULT_OVERDRAFT_LIMIT = 10000.0
        +overdraft_limit
        +get_available_withdrawal_limit()
        +get_overdraft_used()
        +withdraw(amount)
    }
    Account <|-- SavingsAccount
    Account <|-- CurrentAccount
```

```text
smart-banking-system/
├── main.py                  # CLI menu loop & module integration
├── models/
│   ├── __init__.py
│   ├── account.py           # Account base class (encapsulation, deposits, receipts)
│   ├── savings.py           # SavingsAccount (Rs. 1,000 min balance, Rs. 10,000 daily limit)
│   └── current.py           # CurrentAccount (overdraft facility & utilization tracking)
├── services/
│   ├── __init__.py
│   ├── transaction.py       # Transaction & TransactionHistory engine (unique ref IDs)
│   ├── validator.py         # Input validation helpers & custom BankingError hierarchy
│   └── bonus.py             # Daily transaction summary & configurable account-type fees
├── tests/
│   └── test_banking.py      # Unit, boundary, and PS workflow test suite
└── README.md
```

---

## Banking Rules, Constraints & Validation

| Rule Area | Enforced Policy |
| :--- | :--- |
| **Monetary Amounts** | Must be numeric and strictly greater than `0` (`InvalidAmountError` otherwise). |
| **Account Numbers** | Non-empty and unique across the bank (`DuplicateAccountError` on duplicates). |
| **Account Types** | Validated case-insensitively as `Savings` or `Current` (`InvalidAccountTypeError`). |
| **Savings Minimum Balance** | Opening balance and post-withdrawal balance must remain at least **Rs. 1,000.00**. |
| **Savings Daily Withdrawal Limit** | Cumulative daily cash withdrawals must not exceed **Rs. 10,000.00**. |
| **Current Account Overdraft** | Withdrawals allowed up to `balance + overdraft_limit` (default **Rs. 10,000.00**). |
| **Failed Transactions** | Rejected with clear error messages; balance and transaction history remain untouched. |

### Bonus Challenge Features (`services/bonus.py`)

- **Configurable Transaction Fees:** Supports `fixed` or `percentage` fees per account type (`savings` / `current`).
- **Daily Transaction Summary:** Aggregates daily transaction count, total deposits, total withdrawals, and total volume while excluding failed transactions.

---

## Sample Input & Expected Output

**Sample Input:**
```text
Create: A1001, Meera Rao, Savings, opening balance Rs. 5,000
Deposit: Rs. 1,500
Withdraw: Rs. 2,000
Show balance and history
```

**Expected Output (Illustrative):**
```text
Account A1001 created successfully.
Deposit successful: Rs. 1,500.00
Withdrawal successful: Rs. 2,000.00
Available balance: Rs. 4,500.00
History: DEPOSIT +1500; WITHDRAWAL -2000
```

---

## Getting Started & Running

### Prerequisites
- Python 3.9+
- Git

### Setup
```bash
git clone https://github.com/meghana98-LY/NexVault.git
cd NexVault/smart-banking-system
```

### Run the Application
```bash
python main.py
```

### Run the Automated Test Suite
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

The test suite in `tests/test_banking.py` verifies:
- **Valid cases:** Positive amounts, unique account creation, deposits, withdrawals within limits, and the PS sample workflow (`A1001`, `Meera Rao`).
- **Invalid cases:** Non-numeric/`<= 0` amounts, duplicate account numbers, unsupported account types, insufficient funds, and exclusion of failed transactions from history.
- **Boundary cases:** Withdrawing down to exact **Rs. 1,000.00** savings minimum vs. rejecting below Rs. 1,000; exact **Rs. 10,000.00** daily savings limit vs. rejecting **Rs. 10,001.00**; and exact `balance + overdraft_limit` boundary on `CurrentAccount`.

---

## Team Submission Checklist

- [x] Identify classes, attributes, methods, and relationships before coding.
- [x] Use at least 3 classes (`Account`, `SavingsAccount`, `CurrentAccount`) with constructors, encapsulation, and inheritance.
- [x] Create modular user-defined functions/methods using lists, dictionaries, conditions, and loops.
- [x] Include input validation and exception handling with clear error messages.
- [x] Prepare and execute at least 5 test cases covering valid, invalid, and boundary scenarios.
- [ ] Run the integrated end-to-end CLI program across all merged branches for team Q&A.
