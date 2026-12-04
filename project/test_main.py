import os
import tempfile

from main import amount, load, save, total

assert amount("abc") is None
assert amount("0") is None
assert amount("-5") is None
assert amount("250") == 250
assert total([100, 250]) == 350
assert total([]) == 0

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "test_expenses.txt")
    assert load(path) == []
    save(path, [100, 250])
    assert load(path) == [100, 250]

print("OK")
