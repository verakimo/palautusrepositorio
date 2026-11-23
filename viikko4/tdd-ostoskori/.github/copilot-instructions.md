# Copilot instructions

## Project overview

This is a small Python shopping-cart exercise implemented with a
test-driven-development workflow.

- `src/tuote.py` defines `Tuote`, a product with a name and integer price.
- `src/ostos.py` defines `Ostos`, a cart line for one product. It tracks
  quantity, prevents quantity from becoming negative, and calculates the line
  total.
- `src/ostoskori.py` defines `Ostoskori`, the shopping cart coordinating
  products and cart lines. Its public API is scaffolded and should be
  implemented consistently with the tests and domain model.
- `src/tests/ostoskori_test.py` contains the cart tests. The tests use
  `unittest.TestCase` but are run with pytest.

The modules use top-level imports such as `from tuote import Tuote`. Run
commands with `src` on `PYTHONPATH`.

## Build and test commands

There is no build or lint configuration in `pyproject.toml`.

The project requires Python 3.14 or newer, as specified by `pyproject.toml` and
`.python-version`.

Run the complete test suite with uv:

```bash
PYTHONPATH=src uv run pytest
```

Run the cart test file only:

```bash
PYTHONPATH=src uv run pytest src/tests/ostoskori_test.py
```

Run a single test:

```bash
PYTHONPATH=src uv run pytest src/tests/ostoskori_test.py::TestOstoskori::test_ostoskorin_hinta_ja_tavaroiden_maara_alussa
```

## Domain conventions

- Preserve the Finnish public method names: `nimi()`, `hinta()`,
  `lisaa_tuote()`, `poista_tuote()`, `tyhjenna()`, and `ostokset()`.
- `Tuote` prices are integer euro amounts. Avoid floating-point currency
  calculations unless the requirements explicitly change.
- An `Ostos` starts with quantity `1`. `muuta_lukumaaraa()` applies a relative
  quantity change and clamps the quantity at zero.
- `Ostos.hinta()` is the current quantity multiplied by the product price.
- Keep product data and cart-line state separate: `Tuote` represents the
  product, while `Ostos` represents that product's quantity in the cart.
- Preserve the existing import style and ensure tests continue to work with
  `PYTHONPATH=src`.
- Keep changes focused on the shopping-cart domain and add or update tests in
  `src/tests/` when implementing behavior.
- Do not change `src/ostos.py` or `src/tuote.py`.
- Do not edit tests unless explicitly requested.
- Implement the absolute minimum code needed to make the tests pass; avoid
  speculative features and unrelated refactoring.
