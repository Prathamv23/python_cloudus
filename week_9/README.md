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