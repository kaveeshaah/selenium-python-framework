# Selenium Python Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-tested-0A9EDC?logo=pytest&logoColor=white)

UI test automation framework for [Sauce Demo](https://www.saucedemo.com), built with Selenium WebDriver, pytest, and the Page Object Model.

## Features

- **Page Object Model** with a shared `BasePage` class
- **Explicit waits** in one place, so there are no `sleep()` calls and fewer flaky tests
- **Parametrized tests**: one test function covers several login scenarios
- **End-to-end checkout flow**: login, add to cart, review cart, enter details, confirm order
- **Screenshot on failure**, saved to disk and embedded in the HTML report
- **HTML report** with a custom title and environment details
- **Headless mode** for faster runs and future CI use

## Tech Stack

- Python 3.11
- Selenium WebDriver 4
- pytest
- pytest-html

## Project Structure

```
selenium-python-framework
├── pages/
│   ├── __init__.py
│   ├── base_page.py        # waits and shared helper methods
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_checkout.py
├── conftest.py             # driver fixture, --headless option, report hooks
├── pytest.ini              # pytest settings
├── requirements.txt
└── .gitignore
```

## Test Cases

| Area | Test | What it checks |
|------|------|----------------|
| Login | `test_valid_login` | Valid user reaches the Products page |
| Login | `test_invalid_login` (4 cases) | Wrong password, locked-out user, empty username, and empty password each show the correct error |
| Inventory | `test_sort_low_to_high` | Prices are in ascending order after sorting |
| Inventory | `test_cart_badge_updates` | Cart badge shows 1 after adding an item |
| Checkout | `test_full_checkout` | Full purchase flow ends with "Thank you for your order!" |

**Total: 8 tests**

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Google Chrome (Selenium downloads the matching driver automatically)

### Installation

```bash
git clone https://github.com/kaveeshaah/selenium-python-framework.git
cd selenium-python-framework

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

pip install -r requirements.txt
```

### Run the tests

```bash
pytest                          # run all tests
pytest --headless               # run without opening a browser window
pytest tests/test_login.py      # run one file
pytest -k checkout              # run tests matching a name
pytest -x                       # stop at the first failure
```

### View the report

After a run, open `report.html` in your browser. It lists every test with its result and duration. If a test fails, the report includes the error log and a screenshot, and the image is also saved in the `screenshots/` folder.

## How It Works

1. **`conftest.py`** provides a `driver` fixture. It opens Chrome and Sauce Demo before each test and closes the browser afterwards.
2. **Page classes** hold the locators and user actions for each page. Tests never use locators directly.
3. **`BasePage`** wraps `find`, `click`, `send_keys`, and `text_of` with explicit waits, so every page waits for elements automatically.
4. **Tests** contain only the steps and the assertions.

Example:

```python
def test_valid_login(driver):
    inventory = LoginPage(driver).login("standard_user", "secret_sauce")
    assert inventory.get_title() == "Products"
```

## Roadmap

- [ ] GitHub Actions CI with a build badge
- [ ] `smoke` and `regression` markers
- [ ] Parallel runs with pytest-xdist
- [ ] Alerts, frames, and multi-window tests
- [ ] Allure reporting
- [ ] Playwright version of the same tests

## Author

**Milani Kaveesha**: [GitHub](https://github.com/kaveeshaah)