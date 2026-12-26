# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "matplotlib",
#     "fizzbuzz-tdd-kata",
#     "pytest==9.2.0",
# ]
# [tool.uv.sources]
# fizzbuzz-tdd-kata = { path = "../dist/fizzbuzz_tdd_kata-0.1.0-py3-none-any.whl" }
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    from collections import Counter

    import marimo as mo
    import matplotlib.pyplot as plt
    import tdd_fizzbuzz_marimo_en

    _outputs, _defs = tdd_fizzbuzz_marimo_en.app.run()
    fizzbuzz = _defs["fizzbuzz"]
    return Counter, fizzbuzz, mo, plt


@app.cell
def _(mo):
    mo.md(r"""
    # FizzBuzz Explorer

    Pick a range below and see how FizzBuzz classifies each number
    in it, both as a list and as a chart of the distribution of
    outputs.

    This notebook consumes the `fizzbuzz_tdd_kata` package — it
    does not reimplement the function.
    """)


@app.cell
def _(mo):
    start = mo.ui.slider(1, 200, value=1, label="Range start")
    end = mo.ui.slider(1, 200, value=100, label="Range end")
    mo.hstack([start, end])
    return end, start


@app.cell
def _(end, fizzbuzz, start):
    lo, hi = sorted((start.value, end.value))
    results = [fizzbuzz(n) for n in range(lo, hi + 1)]
    results
    return (results,)


@app.cell
def _(Counter, plt, results):
    counts = Counter("Number" if r.isdigit() else r for r in results)

    color_map = {
        "Number": "#4c72b0",
        "Fizz": "#dd8452",
        "Buzz": "#55a868",
        "FizzBuzz": "#c44e52",
    }

    fig, ax = plt.subplots()
    ax.bar(
        list(counts.keys()),
        list(counts.values()),
        color=[color_map[key] for key in counts],
    )
    ax.set_ylabel("Count")
    ax.set_title("Distribution of FizzBuzz outputs over the selected range")
    fig


if __name__ == "__main__":
    app.run()
