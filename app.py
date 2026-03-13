import streamlit as st

# -------- Backend Class (Your Code) --------
class BankApplication:
    bank_name = "XYZ Bank"

    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount < self.balance:
            self.balance -= amount
            return f"Transaction Successful. Collected ₹{amount}"
        else:
            return "Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"Deposit Successful. Total Balance: ₹{self.balance}"

    def update_mobile(self, new_number):
        self.mobile_number = new_number
        return f"Mobile number updated: {self.mobile_number}"

    def check_balance(self):
        return f"Total Account Balance: ₹{self.balance}"


# -------- Streamlit UI --------
st.set_page_config(page_title="XYZ Bank", page_icon="🏦", layout="wide")

st.title("🏦 XYZ Bank Application")
st.write("Welcome to the Secure Banking System")

# Sidebar for user details
st.sidebar.header("👤 Create Account")

name = st.sidebar.text_input("Name")
acc = st.sidebar.text_input("Account Number")
age = st.sidebar.number_input("Age", min_value=18)
mobile = st.sidebar.text_input("Mobile Number")
balance = st.sidebar.number_input("Initial Balance", min_value=0)

if st.sidebar.button("Create Account"):
    st.session_state.bank = BankApplication(name, acc, age, mobile, balance)
    st.success("Account Created Successfully!")

# Check if account exists
if "bank" in st.session_state:

    bank = st.session_state.bank

    st.subheader(f"Welcome {bank.name}")

    option = st.selectbox(
        "Choose Transaction",
        ["Check Balance", "Deposit Money", "Withdraw Money", "Update Mobile Number"]
    )

    if option == "Check Balance":
        if st.button("Check"):
            st.info(bank.check_balance())

    elif option == "Deposit Money":
        amount = st.number_input("Enter Amount", min_value=1)
        if st.button("Deposit"):
            st.success(bank.deposit(amount))

    elif option == "Withdraw Money":
        amount = st.number_input("Enter Amount", min_value=1)
        if st.button("Withdraw"):
            result = bank.withdraw(amount)
            if "Successful" in result:
                st.success(result)
            else:
                st.error(result)

    elif option == "Update Mobile Number":
        new_mobile = st.text_input("Enter New Mobile Number")
        if st.button("Update"):
            st.success(bank.update_mobile(new_mobile))

else:
    st.warning("Please create an account from the sidebar to start banking.")