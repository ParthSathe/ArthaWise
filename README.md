# ArthaWise — Personal Expense Tracker

**Problem:** Students and early-career professionals need a simple way to understand where their money goes.

**Features:** Account registration/login/logout, password hashing, private transactions per account, income/expense entry with editable amount, category dropdowns for expenses and income, custom category support, balance summary, transaction history and delete.

**Stack:** Python, Flask, SQLite, HTML, CSS, Jinja.

**Run:** `python -m venv .venv` → activate environment → `pip install -r requirements.txt` → `python app.py` → open http://127.0.0.1:5000/register.

**Interview story:** I built a Flask application with user authentication and a relational transaction table. Each transaction is linked to its owner. SQL aggregate queries calculate income, expenses and balance.

**Production improvements:** CSRF protection, rate limiting, secure cookie configuration, environment-based secret key, tests and CSV export.


## Visual theme
This project uses a distinct **Emerald + Lime** dark interface theme for its dashboard, login, and registration pages.


**Amount entry:** Type any positive amount directly into the Amount field (decimals supported, e.g. 125.50). No preset amount options are used.

**Categories:** Choose from common expense categories (Food & Dining, Groceries, Transport, Shopping, Bills & Utilities, Rent, Health & Medical, Education, Entertainment, Travel, Personal Care, Subscriptions, Gifts & Donations) or income categories (Salary, Freelance, Business, Investment, Gift, Refund). Select Other to enter a custom category. The list changes when you switch between Expense and Income.


**Brand identity:** ArthaWise uses a custom logo on the login/registration screen and a compact logo + project name in the dashboard header.
