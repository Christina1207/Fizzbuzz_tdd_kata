# FizzBuzz TDD Kata

A Python implementation of the classic FizzBuzz problem, developed using **Test-Driven Development (TDD)** and progressively evolved from a notebook experiment into a reusable, tested, and packaged Python project.

The project demonstrates Python packaging, automated testing, code quality tools, command-line interfaces, interactive notebooks, and continuous integration and deployment.

## Features

- **FizzBuzz implementation:** Converts positive integers according to the classic FizzBuzz rules.
- **Python package:** Reusable business logic that can be imported into other Python applications.
- **Unit tests:** Automated tests using pytest.
- **Code quality:** Formatting and linting with Ruff, static type checking with mypy, and test coverage enforcement.
- **Command-line interface:** Run FizzBuzz for a single number or a range of numbers.
- **Interactive explorer:** Explore FizzBuzz results using interactive sliders and a dynamic chart.
- **Continuous integration:** GitHub Actions automatically runs formatting, linting, type checking, and tests.
- **GitHub Pages:** Deploys the interactive explorer as a browser-based application using WebAssembly.

## FizzBuzz Rules

For a given positive integer:

| Condition | Output |
|---|---|
| Divisible by both 3 and 5 | `FizzBuzz` |
| Divisible by 3 only | `Fizz` |
| Divisible by 5 only | `Buzz` |
| Otherwise | The number itself |

Invalid inputs (zero, negative numbers, or non-integers) raise a `ValueError`.

## Installation

The project uses [uv](https://docs.astral.sh/uv/) for dependency and environment management.

Clone the repository:

```bash
git clone https://github.com/Christina1207/Fizzbuzz_tdd_kata.git
cd Fizzbuzz_tdd_kata
```

Install the project and its development dependencies:

```bash
uv sync --all-groups
```

## Usage

### Python API

Import and use the FizzBuzz function in your Python code:

```python
from fizzbuzz_tdd_kata import fizzbuzz

print(fizzbuzz(3))   # Fizz
print(fizzbuzz(5))   # Buzz
print(fizzbuzz(15))  # FizzBuzz
print(fizzbuzz(7))   # 7
```

### Command-Line Interface

Run FizzBuzz for a single number:

```bash
uv run fizzbuzz-kata 15
```

Output:

```text
FizzBuzz
```

Run FizzBuzz over an inclusive range:

```bash
uv run fizzbuzz-kata --start 1 --end 20
```

The command prints the FizzBuzz result for every number in the selected range.

### Interactive Explorer

Launch the Marimo notebook locally:

```bash
uv run marimo edit notebooks/fizzbuzz_explorer.py
```

The explorer allows users to:
- Select a range using interactive sliders.
- View the FizzBuzz result for every number in the selected range.
- Visualize the distribution of outputs in a bar chart.


## Development

### Project Structure

```text
Fizzbuzz_tdd_kata/
├── .github/
│   └── workflows/
│       ├── tests.yml
│       └── deploy-pages.yml
├── notebooks/
│   ├── tdd_fizzbuzz_marimo_en.py
│   └── fizzbuzz_explorer.py
├── src/
│   └── fizzbuzz_tdd_kata/
│       ├── __init__.py
│       ├── core.py
│       └── cli.py
├── tests/
│   ├── test_core.py
│   └── test_cli.py
├── pyproject.toml
├── uv.lock
└── README.md
```

### Running Tests

Run the test suite with coverage:

```bash
uv run pytest --cov=src --cov-report=term-missing
```

The project enforces a minimum test coverage of 90%.


### Continuous Integration

GitHub Actions runs the quality checks and test suite across Python 3.11, 3.12, and 3.13.

The deployment workflow reuses the testing workflow to ensure that the interactive application is only deployed after successful checks.

## Technologies

- **Language:** Python 3.11+
- **Package and environment management:** uv
- **Build backend:** Hatchling
- **Testing:** pytest, pytest-cov
- **Code quality:** Ruff
- **Static type checking:** mypy
- **Interactive notebooks:** Marimo
- **Visualization:** Matplotlib
- **WebAssembly runtime:** Pyodide
- **CI/CD:** GitHub Actions
- **Hosting:** GitHub Pages

## License

This project is distributed under the MIT License.