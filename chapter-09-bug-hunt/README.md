# Chapter 9: Python Debugging and Testing

Mini-project: **Bug Hunt**

> This code has not been run or tested yet. The expected output below comes from
> the cookbook and from reading the code.

## Project objective

Learn to find bugs with a debugger and to catch them with unit tests, then use
both on a small program with bugs hidden in it.

## Concepts covered

- **Debugging:** finding the part of a program that causes an error. Reproduce
  it, simplify it, narrow it down, then fix it.
- **Breakpoint:** a line where the debugger pauses the program.
- **Stepping:** *next* runs a line; *step* also goes into the function it calls.
- **Stack:** the chain of function calls that led to the current line.
- **Remote debugging:** controlling a debugger over a network connection.
- **Software testing:** looking for defects. It can show that bugs exist, not
  that there are none.
- **Unit test:** checks one small part of a program on its own. The result is
  **OK**, **FAIL** (an assertion failed) or **ERROR** (another exception).

## Cookbook code snippets implemented

| Recipe | File |
|--------|------|
| Winpdb Reborn | `debugging/winpdb_reborn_code_example.py` |
| pdb (command line, interpreter) | `debugging/pdb_test.py` |
| pdb `set_trace()` | `debugging/pdb_set_trace.py` |
| rpdb | `debugging/rpdb_code_example.py` |
| unittest: simple test | `testing/unittest_simple.py` |
| unittest: outcomes | `testing/unittest_outcomes.py` |
| unittest: true and false | `testing/unittest_truth.py` |
| unittest: failure message | `testing/unittest_failwithmessage.py` |
| unittest: exceptions | `testing/unittest_exception.py` |
| nose | `testing/testset.py` |

`bug_hunt/` is the added mini-project.

## Changes from the book

- `assertTrue`, `assertFalse` and `assertRaises` replace `failUnless`, `failIf`
  and `failUnlessRaises`, which current Python no longer has.
- **nose** is not maintained and does not run on current Python versions.
  `testset.py` keeps the same test style, with its own `eq_`, and runs with
  pytest.
- **rpdb:** one debugger object is created and used, instead of two on the same
  port.
- **Winpdb example:** indentation is fixed so the thread code is inside `main()`.

## Project structure

```text
chapter-09-bug-hunt/
├── README.md
├── requirements.txt
├── debugging/
│   ├── winpdb_reborn_code_example.py
│   ├── pdb_test.py
│   ├── pdb_set_trace.py
│   └── rpdb_code_example.py
├── testing/
│   ├── unittest_simple.py
│   ├── unittest_outcomes.py
│   ├── unittest_truth.py
│   ├── unittest_failwithmessage.py
│   ├── unittest_exception.py
│   └── testset.py
└── bug_hunt/
    ├── gradebook.py
    └── test_gradebook.py
```

## Setup instructions

`pdb` and `unittest` come with Python. For rpdb and pytest:

```powershell
pip install -r requirements.txt
```

**rpdb** needs a telnet client. On Windows, run this once in a terminal opened
as administrator:

```powershell
dism /online /Enable-Feature /FeatureName:TelnetClient
```

**Winpdb Reborn** is optional. It is an old project that may not install or run
on current Python versions:

```powershell
pip install winpdb-reborn
```

## How to run the project

### Debugging (folder `debugging`)

```powershell
python -m pdb pdb_test.py
```

```powershell
python pdb_set_trace.py
```

From the Python interpreter:

```python
import pdb, pdb_test
pdb.run("pdb_test.Pdb_test(10).go()")
```

Remote debugging needs two terminals:

```powershell
python rpdb_code_example.py
```

```powershell
telnet localhost 4444
```

Winpdb Reborn:

```powershell
python -m winpdb winpdb_reborn_code_example.py
```

Set breakpoints by double-clicking a line. F5 continues, F6 runs the next line,
F7 steps into a call and F8 runs to the selected line.

### Useful pdb commands

| Command | Short | Action |
|---------|-------|--------|
| `where` | `w` | show the call stack |
| `list` | `l` | show the code around the current line |
| `next` | `n` | run the next line |
| `step` | `s` | step into a call |
| `continue` | `c` | run to the next breakpoint |
| `break 12` | `b 12` | set a breakpoint on line 12 |
| `up`, `down` | `u`, `d` | move through the stack |
| `args` | `a` | show the function's arguments |
| `pp name` | | print a value neatly |
| `quit` | `q` | leave the debugger |

### Testing (folder `testing`)

```powershell
python unittest_outcomes.py -v
```

Run the other `unittest_` files the same way. For the nose-style test:

```powershell
python -m pytest -v testset.py
```

### Bug Hunt (folder `bug_hunt`)

1. Run the tests and read what fails:

```powershell
python -m unittest -v test_gradebook
```

2. Debug the program. For example, type `b average`, then `c`, then `a`:

```powershell
python -m pdb gradebook.py
```

3. Fix one bug at a time and run the tests again until all four pass.

## Expected output

- `pdb_test.py`: the debugger stops at the first line. After `c` it prints
  `---> 0` to `---> 9`.
- `rpdb_code_example.py`: waits for the telnet connection. After you type `c`
  there, ten `my_func called by thread N ...` lines appear.
- `unittest_simple.py`, `unittest_truth.py`, `unittest_exception.py`: `OK`.
- `unittest_outcomes.py`: `FAILED (failures=1, errors=1)`, on purpose.
- `unittest_failwithmessage.py`: fails with
  `The failure message goes here`, on purpose.
- `testset.py`: one test, `test_mult`, passes.
- `test_gradebook`: `FAILED (failures=4)` before you fix the bugs, `OK` after.

## Bug Hunt answers

<details>
<summary>Open only after you have tried</summary>

1. `average` divides by `len(scores) - 1` instead of `len(scores)`.
2. `highest` starts at 0, so it fails when every score is negative. Start with
   `scores[0]`, or use `max(scores)`.
3. `count_passed` uses `>` instead of `>=`.
4. `add_student` shares one default list between calls. Use `students=None` and
   create a new list inside the function.

</details>
