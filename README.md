# NexVault Smart Banking System

A Python-based banking system project for practicing account management,
transactions, validation, bonuses, and object-oriented programming concepts.
## Theoretical Foundations & System Design

NexVault is engineered around core **Object-Oriented Programming (OOP)** principles, **layered software architecture**, and **retail banking domain rules**. Each module translates theoretical computer science concepts into practical financial controls.

---

### 1. Object-Oriented Programming (OOP) Pillars

#### A. Encapsulation & Data Hiding (`models/account.py`)
In banking systems, an account balance must never be modified directly (e.g., `account.balance = -5000`), as arbitrary writes bypass validation, fee calculations, and audit trails.
- **Controlled State Mutation:** The balance is stored as a protected/private attribute (`_balance` or `__balance`) and exposed safely via read-only properties.
- **Single Point of Truth:** State transitions occur exclusively through validated methods (`deposit()` and `withdraw()`), guaranteeing that every balance change generates a receipt and passes domain checks.

#### B. Inheritance & Code Reuse (`models/savings.py`, `models/current.py`)
Both savings and current accounts share foundational attributes—such as an account number, holder name, balance, and deposit behavior—while differing in withdrawal rules.
- **Base Class (`Account`):** Centralizes common state, deposit logic, and receipt formatting to eliminate duplicate code (DRY principle).
- **Specialized Subclasses:** `SavingsAccount` and `CurrentAccount` inherit core state and extend withdrawal behavior to enforce account-specific financial policies.

#### C. Polymorphism & Method Overriding
The CLI controller (`main.py`) and transaction engine (`services/transaction.py`) interact with any account through a unified `Account` interface without needing conditional checks (`if type == "savings"`).
- **Runtime Dispatch:** Calling `account.withdraw(amount)` dynamically executes the subclass-specific rule:
  - `SavingsAccount.withdraw()` enforces a **minimum balance floor** and a **daily cumulative withdrawal ceiling**.
  - `CurrentAccount.withdraw()` allows negative balances down to a pre-approved **overdraft limit**.

#### D. Abstraction
Complex internal mechanics—such as UUID generation, duplicate request hashing, daily limit tracking, and fee deduction—are abstracted behind clean method signatures (`process_transaction()`, `validate_request()`, `generate_daily_summary()`). Callers only specify *what* operation to perform, not *how* internal ledgers or counters update.

---

### 2. Software Engineering & Architectural Principles

#### Layered Architecture & Separation of Concerns
NexVault decouples user interaction, domain rules, and cross-cutting operational services into three distinct tiers:

```text
┌──────────────────────────────────────────────────────────┐
│  Presentation Layer (main.py)                            │
│  • CLI menu loop, user prompts, formatted console output │
└────────────────────────────┬─────────────────────────────┘
                             │ delegates actions
┌────────────────────────────▼─────────────────────────────┐
│  Service Layer (services/)                               │
│  • validator.py   → Input & idempotency checks           │
│  • transaction.py → Immutable audit log & unique IDs     │
│  • bonus.py       → Daily summaries & fee engine         │
└────────────────────────────┬─────────────────────────────┘
                             │ mutates state safely
┌────────────────────────────▼─────────────────────────────┐
│  Domain Model Layer (models/)                            │
│  • account.py     → Base Account state & receipts        │
│  • savings.py     → Min balance & daily cap rules        │
│  • current.py     → Overdraft ceiling rules              │
└──────────────────────────────────────────────────────────┘
> [!NOTE]
> This repository currently contains the initial project scaffold. The source
> and test modules are placeholders and the application is not yet runnable.

## Table of Contents

- [Overview](#overview)
- [Project Status](#project-status)
- [Planned Features](#planned-features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Getting Started](#getting-started)
- [Running the Application](#running-the-application)
- [Running Tests](#running-tests)
- [Development Guidelines](#development-guidelines)
- [Contributing](#contributing)
- [License](#license)

## Overview

NexVault is organized as a modular Python console application. The intended
design separates account data models from banking services so that validation,
transaction processing, and reward logic can be developed and tested
independently.

The project is intended to cover the following banking concepts:

- Savings and current account behavior
- Deposits and withdrawals
- Balance and account validation
- Transaction processing
- Bonus or reward calculations

## Project Status

| Area | Status |
| --- | --- |
| Project structure | Created |
| Account models | Planned |
| Banking services | Planned |
| Console entry point | Planned |
| Automated tests | Placeholder only |
| External dependencies | None declared |

## Planned Features

- Create and manage savings and current accounts
- Deposit funds and withdraw funds safely
- Validate account details and monetary operations
- Track and process account transactions
- Calculate account bonuses according to defined banking rules
- Provide clear error messages for invalid operations
- Add unit tests for models and services

## Project Structure

```text
smart-banking-system/
|-- main.py                 # Intended application entry point
|-- models/
|   |-- account.py          # Common account model
|   |-- savings.py          # Savings account behavior
|   `-- current.py          # Current account behavior
|-- services/
|   |-- bonus.py            # Bonus calculation rules
|   |-- transaction.py      # Transaction processing
|   `-- validator.py        # Input and account validation
|-- tests/
|   `-- test_banking.py     # Banking unit tests
`-- README.md
```

Package `__init__.py` files are included to support Python package imports.

## Requirements

- Python 3.9 or later
- `pip`
- A terminal or Python-compatible IDE
- Git, for cloning and contributing to the repository

No third-party Python packages are currently required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/meghana98-LY/NexVault.git
cd NexVault/smart-banking-system
```

### 2. Create a virtual environment

**Windows (PowerShell)**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Confirm the Python environment

```bash
python --version
```

No dependency installation is needed while the project has no third-party
dependencies.

## Running the Application

An application entry point will be available once `main.py` is implemented.
At this stage, running it does not start a banking workflow:

```bash
python main.py
```

## Running Tests

The test module is currently empty. Once tests are added, run the standard
library test discovery command from the project directory:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

This command can also be used to verify that test modules remain free of
collection and import errors as the implementation grows.

## Development Guidelines

- Keep account state and behavior in `models/`
- Keep reusable operations in `services/`
- Keep executable and console-flow code in `main.py`
- Place unit tests in `tests/`
- Use descriptive names and type hints where practical
- Validate monetary amounts and account operations before changing balances
- Avoid adding third-party dependencies unless they provide clear project value
- Update this README when commands or public behavior change

## Contributing

Contributions are welcome once an implementation milestone is ready.

1. Fork the repository.
2. Create a branch from `integrator`:

   ```bash
   git switch -c feature/your-feature-name
   ```

3. Implement the change and add focused tests.
4. Run the test suite.
5. Commit the change with a clear, descriptive message.
6. Open a pull request describing the behavior changed and how it was tested.

Please do not include account credentials, personal data, or real banking
information in issues, commits, tests, or example data.

## License

No license has been selected for this repository. All rights remain with the
project owner until a license is explicitly added.
