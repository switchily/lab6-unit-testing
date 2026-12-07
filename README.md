# Lab 6: Unit Testing with pytest
Group 6 project

## What this project is

This project is Lab 6 for practicing unit testing with pytest and test-driven development (TDD). It contains a BankAccount class, a Stack class, and tests for their behavior.

## Files

- `stack.py`: Implements the Stack class, including `push`, `pop`, `peek`, `size`, and `is_empty`.
- `bank_account.py`: Implements the BankAccount class.
- `tests/test_stack.py`: Contains pytest tests for the Stack class.
- `tests/__init__.py`: Marks the plural `tests` folder as a Python package so it is distinct from the separate `test` folder.
- `tests/requirements.txt`: A duplicate pytest dependency file; use the root requirements file to install dependencies.
- `requirements.txt`: Lists pytest, the project's test dependency.
- `.gitignore`: Excludes Python bytecode and pytest cache files.
- `test/__init__.py`: Marks the singular `test` folder as a package so pytest can distinguish it from `tests`.
- `test/requirements.txt`: A duplicate pytest dependency file.
- `test/stack.py`: An empty placeholder in the singular `test` folder; the active Stack implementation is in the root `stack.py`.
- `test/test_stack.py`: An empty placeholder in the singular `test` folder; the active tests are in `tests/test_stack.py`.
- `README.md`: Provides project information and instructions.

## How to install

Install the project's test dependency with:

```bash
pip install -r requirements.txt
```

## How to run the tests

Run the test suite with:

```bash
python -m pytest -v
```

## Team members

- Mono: Group Lead
- Mide: BankAccount Developer
- Inioluwa: Normal-Case Tests (6.1)
- Kaay: Boundary-Case Tests (6.1)
- Leo: Exception Tests (6.1)
- Lola: Parametrize (6.2)
- Macho: Fixtures and Test Merger (6.2)
- Tobi: TDD Stack A (6.3)
- Sulayman: TDD Stack B (6.3)
- Peter: Report Lead
