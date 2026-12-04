# learn-python

Exercises and the final project from the "Fundamentals of Computer Programming"
course (WSB University), written in Python 3 in GitHub Codespaces.

## How to run the final program

```
python3 06-final-project/main.py
```

## Features

- A menu with five options: `1` add, `2` subtract, `3` multiply, `4` divide, `0` exit.
- After every operation the menu is shown again.
- Numbers may have a decimal part (e.g. `2.5`).
- Division by zero prints a message instead of crashing.
- An unknown option prints `Unknown option` and returns to the menu.
- `0` prints a goodbye message and ends the program.

## Limitations

- The program assumes the numbers are typed correctly; text such as `abc`
  instead of a number stops the program with a `ValueError`.
- Results are printed as floats (e.g. `5.0`).

## Tests

| Input (one line per value) | Expected result |
| --- | --- |
| `1`, `2`, `3`, `0` | `Result: 5.0`, then `Goodbye!` |
| `2`, `2`, `5`, `0` | `Result: -3.0` |
| `3`, `4`, `2.5`, `0` | `Result: 10.0` |
| `4`, `9`, `2`, `0` | `Result: 4.5` |
| `4`, `1`, `0`, `0` | `Cannot divide by zero.` |
| `7`, `0` | `Unknown option. Choose 0-4.` |
| `x`, `0` | `Unknown option. Choose 0-4.` |
| `0` | `Goodbye!` |

## Exercise folders

- `01-variables` - variables and data types
- `02-input-output` - `print()`, `input()`, conversion
- `03-arithmetic` - operators and a simple calculator
- `04-conditions` - `if`, `else`, `elif`
- `05-loops` - `for`, `while`, nested loops
- `06-final-project` - the calculator menu
