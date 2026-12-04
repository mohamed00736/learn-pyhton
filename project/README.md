# Expense register

## Purpose of the program

A console program that records expenses (in cents), shows their total and keeps
the data in a text file between runs.

## Requirements and acceptance criteria

- Menu: `1` add an expense, `2` show the total, `0` exit; another option prints `Unknown option`.
- An amount is a positive whole number of cents; `abc`, `0` or `-5` prints `Invalid amount`
  and nothing is saved.
- The total of `100` and `250` is `350`.
- Data is saved to `expenses.txt` after every change and loaded at start.
- A missing file means an empty list; a damaged file prints `Cannot read the data`
  and is not overwritten.

## Increment plan (history)

1. README with the plan.
2. Functions, a list and the menu (`main.py`).
3. Persistent data: `load` and `save` (`expenses.txt` is in `.gitignore`).
4. Validation and error handling: `amount()`.
5. Tests in `test_main.py`.
6. README completed and the project handed in.

## How to run

```
cd project
python3 main.py
```

Run the tests from the same folder:

```
python3 test_main.py
```

## Tests

| Case | Input | Expected result |
| --- | --- | --- |
| Typical | `1`, `100`, `1`, `250`, `2`, `0` | `350` |
| Invalid amount | `1`, `abc` | `Invalid amount` |
| Boundary | `1`, `0` | `Invalid amount` |
| Negative | `1`, `-5` | `Invalid amount` |
| Unknown option | `7` | `Unknown option` |
| Empty list | `2` | `0` |
| Running again | `2` after a restart | the previous total (data loaded from the file) |
| Automated | `python3 test_main.py` | `OK` |

## Limitations

- Amounts are whole cents only.
- One user, one local data file.
