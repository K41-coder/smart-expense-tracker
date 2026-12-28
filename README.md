# Smart Expense Tracker

A lightweight personal finance dashboard built with **Python, Flask, SQLite, HTML, CSS, and JavaScript**.

## Features
- Add income and expense transactions
- Monthly income, expense, and balance overview
- Expense breakdown by category
- Search and filter transaction history
- Delete transactions
- Export all transactions to CSV
- Responsive dashboard layout
- Local SQLite storage (no external database required)

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

The database file `expenses.db` is created automatically on first run.

## Push to GitHub

Create an empty repository on GitHub named `smart-expense-tracker`, then run these commands in this folder:

```bash
git init
git add .
git commit -m "Build smart expense tracker"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/smart-expense-tracker.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Notes
- This is a local starter application. It does not include user accounts or cloud synchronization.
- Before deploying publicly, set a strong secret key using an environment variable, turn off Flask debug mode, and add authentication and CSRF protection.
- Do not put personal financial information into a publicly hosted demo.
