# Contributing to FrameFlaw

Thank you for your interest in improving FrameFlaw. Bug reports, new linkage chemistries and
new defect types are especially welcome.

## Reporting issues

Please open an [issue](https://github.com/zakir2022/frameflaw/issues) and include:

- the FrameFlaw version (`python -c "import frameflaw; print(frameflaw.__version__)"`) and Python version,
- the command or script you ran,
- a minimal structure file (CIF) that reproduces the problem, if you can share it,
- the expected and actual behaviour.

## Development setup

```bash
git clone https://github.com/zakir2022/frameflaw.git
cd frameflaw
pip install -e ".[dev]"         # also installs reticore from PyPI
```

## Before opening a pull request

```bash
ruff check src tests examples scripts
pytest -q --doctest-modules src tests
```

- Add or update tests in `tests/` for any change in behaviour.
- Test structures come from `frameflaw.build.model_cof`; do not commit large CIF files.
- A new linkage needs a detector, terminal groups that conserve the hydrolysis
  stoichiometry, and a model COF or small test structure.
- Keep the scientific conventions explicit: state reference states, units (eV, Å) and any
  corrections in docstrings.
- Add a line to the `[Unreleased]` section of `CHANGELOG.md`.

Continuous integration runs the same checks on Python 3.11, 3.12 and 3.13.

## Getting help

Questions about using FrameFlaw are welcome as
[GitHub issues](https://github.com/zakir2022/frameflaw/issues); please search the
existing ones first. For anything you would rather not post publicly, email the
maintainer, Zakir Ullah (azazay1@gmail.com).

## Code of conduct

Everyone taking part in this project is expected to follow the
[code of conduct](CODE_OF_CONDUCT.md).
