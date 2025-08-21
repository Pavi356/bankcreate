import streamlit as st

# Simple BankAccount class for demonstration
class BankAccount:
    def __init__(self, name, initial_balance=0):
        self.name = name
        self.balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True, f"Deposited {amount}. New balance: {self.balance}"
        else:
            return False, "Deposit amount must be positive"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be positive"
        elif self.balance >= amount:
            self.balance -= amount
            return True, f"Withdrew {amount}. New balance: {self.balance}"
        else:
            return False, "Insufficient balance"

    def get_balance(self):
        return self.balance

# Initialize bank account in session state
if "account" not in st.session_state:
    st.session_state.account = BankAccount("User", 0)

st.title("🏦 Bank Menu")

# Display menu using selectbox
choice = st.selectbox(
    "Choose an action:",
    ["Deposit", "Withdraw", "Check Balance", "Exit"]
)

if choice == "Deposit":
    amount = st.number_input("Enter amount to deposit:", min_value=0)
    if st.button("Deposit"):
        success, msg = st.session_state.account.deposit(amount)
        if success:
            st.success(msg)
        else:
            st.error(msg)

elif choice == "Withdraw":
    amount = st.number_input("Enter amount to withdraw:", min_value=0)
    if st.button("Withdraw"):
        success, msg = st.session_state.account.withdraw(amount)
        if success:
            st.success(msg)
        else:
            st.error(msg)

elif choice == "Check Balance":
    st.info(f"Current balance: ${st.session_state.account.get_balance()}")

elif choice == "Exit":
    st.write("Thanks for using the bank app! 👋")
