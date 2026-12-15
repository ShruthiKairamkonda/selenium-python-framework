[![CI](https://github.com/ShruthiKairamkonda/selenium-python-framework/actions/workflows/ci.yml/badge.svg)](https://github.com/ShruthiKairamkonda/selenium-python-framework/actions/workflows/ci.yml) ![Selenium](https://img.shields.io/badge/Selenium-Python-green) ![pytest](https://img.shields.io/badge/pytest-POM-blue)

# Selenium Python Framework Demo

## Problem
Python UI suites need maintainable page objects and deterministic waits.

## Design
Selenium WebDriver + Python + pytest: Page Object Model, explicit waits, fixtures for driver lifecycle, pytest markers (smoke/regression), parallel with pytest-xdist, HTML reports. Clean-room, public demo targets only. No employer code or data.

## How to run
```bash
pip install -r requirements.txt && pytest
```
CI runs `python -m pytest --collect-only -q`.

## Author
Shruthi Kairamkonda — QA / Quality Engineering portfolio. Clean-room demo.
