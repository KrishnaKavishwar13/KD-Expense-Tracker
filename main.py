import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO

# Initialize session state for expenses if not present
if 'expenses' not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Description'])

def add_expense(date, category, amount, description):
    """Adds a new expense entry to the session state DataFrame."""
    new_expense = pd.DataFrame([[date, category, float(amount), description]], columns=st.session_state.expenses.columns)
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)

def load_expenses(uploaded_file):
    """Loads expenses from a CSV file."""
    if uploaded_file is not None:
        st.session_state.expenses = pd.read_csv(uploaded_file)
        st.success("Expenses loaded successfully!")

def save_expenses():
    """Saves expenses as a CSV file and provides a download link."""
    output = BytesIO()
    st.session_state.expenses.to_csv(output, index=False)
    output.seek(0)
    st.download_button("Download Expenses", output, file_name="expenses.csv", mime="text/csv")

def visualize_expenses():
    """Visualizes expenses using a bar chart."""
    if not st.session_state.expenses.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.barplot(
            data=st.session_state.expenses, 
            x='Category', 
            y='Amount', 
            palette="coolwarm",  
            ax=ax, 
            errorbar=None  # Updated from ci=None to avoid deprecation warning
        )
        plt.xticks(rotation=45)
        plt.title("Expenses by Category")
        st.pyplot(fig)
    else:
        st.warning("No expenses to visualize!")

# Streamlit UI
st.title("KD Expense Tracker")

# Sidebar - Add Expense
with st.sidebar:
    st.header("Add Expense")
    date = st.date_input("Date")
    category = st.selectbox("Category", ['Food', 'Transport', 'Entertainment', 'Utilities', 'Other'])
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")
    description = st.text_input("Description")
    
    if st.button("Add Expense"):
        add_expense(date, category, amount, description)
        st.success("Expense Added!")

    # File Operations
    st.header("File Operations")
    uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])
    if uploaded_file:
        load_expenses(uploaded_file)
    
    save_expenses()

# Main Section
st.header("Expenses")
st.dataframe(st.session_state.expenses)

# Visualization Section
st.header("Visualization")
if st.button("Visualize Expenses"):
    visualize_expenses()