# Amazon Automation Tests — TestMu AI Assessment

Automated test suite for the **Customer Engineering Intern** assignment.

| Test Case | Action |
|-----------|--------|
| TC-1 | Search **iPhone** on Amazon → open first result → print price → add to cart |
| TC-2 | Search **Samsung Galaxy** on Amazon → open first result → print price → add to cart |

Both tests run **in parallel** via `pytest-xdist`.

---

## Tech Stack

| Layer | Choice |
|-------|--------|
| Language | Python 3.9+ |
| Automation | Playwright (sync API) |
| Test runner | pytest |
| Parallelism | pytest-xdist (`-n 2`) |

---

## Prerequisites

- Python 3.9 or higher
- pip

---

## Setup & Run

### 1 — Clone the repo

```bash
git clone https://github.com/<your-username>/testmu-amazon-automation.git
cd testmu-amazon-automation
```

### 2 — Create a virtual environment (recommended)

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3 — Install dependencies

```bash
pip install -r requirements.txt
playwright install chromium
```

### 4 — Run the tests (parallel by default)

```bash
pytest
```

The `-n 2` flag in `pytest.ini` launches both test cases simultaneously in separate worker processes.

#### Run sequentially (optional)

```bash
pytest -n 0
```

#### Run a single test

```bash
pytest test_amazon.py::test_iphone_add_to_cart -v -s
pytest test_amazon.py::test_galaxy_add_to_cart -v -s
```

---

## Expected Console Output

```
[TC-1 iPhone] Starting test for: iPhone
[TC-1 iPhone] Product : Apple iPhone 15 (128 GB) – Black
[TC-1 iPhone] Price   : $799.00
[TC-1 iPhone] ✅ Added to cart successfully

[TC-2 Galaxy] Starting test for: Samsung Galaxy
[TC-2 Galaxy] Product : Samsung Galaxy S24 Ultra 5G AI Smartphone
[TC-2 Galaxy] Price   : $1,199.99
[TC-2 Galaxy] ✅ Added to cart successfully
```

> Prices are live from Amazon and will vary.

---

## Bonus — Running on LambdaTest Cloud

1. Sign up at [LambdaTest.com](https://www.lambdatest.com) and grab your **Username** and **Access Token** from the dashboard.

2. Install the LambdaTest Playwright plugin:

```bash
pip install lambdatest-playwright-driver
```

3. Set environment variables:

```bash
export LT_USERNAME="your_username"
export LT_ACCESS_KEY="your_access_key"
```

4. Update the browser launch in `test_amazon.py` to use the LambdaTest CDP endpoint:

```python
import os, json

capabilities = {
    "browserName": "Chrome",
    "browserVersion": "latest",
    "LT:Options": {
        "platform": "Windows 10",
        "build": "Amazon Automation - TestMu Assessment",
        "name": "iPhone & Galaxy Cart Test",
        "user": os.environ["LT_USERNAME"],
        "accessKey": os.environ["LT_ACCESS_KEY"],
    },
}

cdp_url = (
    f"wss://cdp.lambdatest.com/playwright?"
    f"capabilities={json.dumps(capabilities)}"
)

browser = p.chromium.connect(cdp_url)
```

5. Re-run `pytest` — results will appear in your LambdaTest dashboard.

---

## Project Structure

```
testmu-amazon-automation/
├── test_amazon.py   # All test cases + helper
├── pytest.ini       # Parallel execution config
├── requirements.txt # Python dependencies
└── README.md
```

---

## Notes

- Tests run in **headless** mode by default. Change `headless=True` → `headless=False` in `test_amazon.py` to watch the browser.
- Amazon occasionally shows CAPTCHAs or geo-redirects. Re-running usually resolves this.
- Price extraction uses multiple CSS selectors to handle Amazon's A/B layout changes.
