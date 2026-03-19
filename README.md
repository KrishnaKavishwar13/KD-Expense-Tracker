# KD Expense Tracker

A simple, straightforward personal expense tracker built with Python and Streamlit. I made this to have an easy way to log daily expenses, manage them via CSV, and get a quick visual breakdown of where the money is going.

## Features
- Add new expenses with date, category, amount, and text description.
- Save and download the current list to a `expenses.csv` file.
- Upload an existing CSV to easily pick up where you left off.
- Generates a neat bar chart (using Seaborn) to visualize spending by category.

## Running it locally

To run this on your own machine, just clone the repo and install the required packages:

```bash
pip install -r requirements.txt
```

Then start the app:

```bash
streamlit run main.py
```

## How to use
When the app opens in your browser:
1. Use the left sidebar to enter a new expense and hit **Add Expense**.
2. Click **Download Expenses** to save your updated spreadsheet before you leave.
3. Click the **Visualize Expenses** button at the bottom to see a breakdown chart of your categories.

---
*Note: Your personal `expenses.csv` is added to `.gitignore`, so your own financial data won't be pushed when committing to this project.*
