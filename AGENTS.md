## Cursor Cloud specific instructions

This is a single-file Python repository containing a quicksort implementation (`quicksort.py`). There are no external dependencies — only the Python 3 standard library is used.

### Running

- **Interactive mode:** `python3 quicksort.py` (prompts for comma- or space-separated integers)
- **Piped input:** `echo "5 3 8 1" | python3 quicksort.py`
- **As a library:** `from quicksort import quicksort, partition`

### Linting

No linter is configured in the repo. `ruff` can be used: `python3 -m ruff check quicksort.py`

### Testing

No test framework is configured. The `quicksort` and `partition` functions can be imported and tested directly in a Python script or REPL.
