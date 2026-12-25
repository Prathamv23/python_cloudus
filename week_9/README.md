# Python and FastAPI – Learning Notes

## 1. What do type hints do at runtime in Python?

Type hints indicate the expected data type of variables, parameters, and return values. Python doesn't enforce them automatically at runtime. They mainly help with code readability and error checking using tools like `mypy`.

## 2. Why does FastAPI care about type hints?

FastAPI uses type hints to:
- Validate incoming data.
- Convert data into the expected types.
- Generate automatic API documentation.
- Return errors for invalid input.

**In simple words:** Type hints help developers understand code, while FastAPI uses them to validate and document API requests.

## 3. List vs tuple

A list can be changed after creation; a tuple cannot. I would choose a tuple for fixed values, such as the allowed priorities ("Low", "Medium", "High"), so they can't be changed by accident. A tuple of hashable values can also be a dictionary key, but a list can't.

## Setup

```
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows PowerShell
source .venv/bin/activate         # macOS / Linux
pip install -r requirements.txt
```

## Run and type check

```
python -m exercise1.py
python -m exercise2.py
python -m exercise3.py
python -m exercise4.py
mypy --strict models.py exercise1.py exercise2.py exercise3.py exercise4.py
```
