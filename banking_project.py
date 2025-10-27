import pandas as pd
import streamlit as st
import os

CSV_FILE = "C:\\Users\\ASUS\\Desktop\\Streamlit\\Bank_Data.csv"
def load_accounts():
    csv_path = "C:\\Users\\ASUS\\Desktop\\Streamlit\\Bank_Data.csv"
    if os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path)
            if not {"Account_No", "Name", "Balance"}.issubset(df.columns):
                raise ValueError("Invalid CSV structure")
            return df
        except Exception as e:
            st.warning(f"CSV corrupted or invalid: {e}. Creating a new file.")
            df = pd.DataFrame(columns=["Account_No", "Name", "Balance"])
            df.to_csv(csv_path, index=False)
            return df
    else:
        df = pd.DataFrame(columns=["Account_No", "Name", "Balance"])
        df.to_csv(csv_path, index=False)
        return df

def save_accounts(accounts):
    accounts.to_csv("C:\\Users\\ASUS\\Desktop\\Streamlit\\Bank_Data.csv", index=False)

if "accounts" not in st.session_state:
    st.session_state.accounts = load_accounts()

def create_account(acc_no, name, balance):
    if acc_no in st.session_state.accounts["Account_No"].values:
        st.warning("Account already exists!")
    else:
        new_data = pd.DataFrame([[acc_no, name, balance]], columns=["Account_No", "Name", "Balance"])
        st.session_state.accounts = pd.concat([st.session_state.accounts, new_data], ignore_index=True)
        save_accounts(st.session_state.accounts)
        st.success(f" Account created for {name} with {balance:.2f}")

def check_balance(acc_no):
    account = st.session_state.accounts[st.session_state.accounts["Account_No"] == acc_no]
    if not account.empty:
        bal = account.iloc[0]["Balance"]
        st.info(f"Current balance in account {acc_no}: {bal:.2f}")
    else:
        st.error(" Account not found.")

def deposit_balance(acc_no, amount):
    index = st.session_state.accounts[st.session_state.accounts["Account_No"] == acc_no].index
    if not index.empty:
        st.session_state.accounts.at[index[0], "Balance"] += amount
        save_accounts(st.session_state.accounts)
        st.success(f"{amount:.2f} deposited to account {acc_no}.")
    else:
        st.error(" Account not found.")

st.title("Simple Bank Management System")
menu = st.sidebar.selectbox("Choose an action", ["Create Account", "Check Balance", "Deposit Money", "View All Accounts"])
if menu == "Create Account":
    st.header(" Create New Account")
    acc_no = st.text_input("Account Number")
    name = st.text_input("Account Holder Name")
    balance = st.number_input("Initial Balance", min_value=0.0, format="%.2f")
    if st.button("Create"):
        if acc_no and name:
            create_account(acc_no, name, balance)
        else:
            st.warning("Please fill all fields.")
elif menu == "Check Balance":
    st.header(" Check Account Balance")
    acc_no = st.text_input("Enter Account Number")
    if st.button("Check"):
        if acc_no:
            check_balance(acc_no)
        else:
            st.warning("Please enter an account number.")
elif menu == "Deposit Money":
    st.header(" Deposit Money")
    acc_no = st.text_input("Enter Account Number")
    amount = st.number_input("Deposit Amount", min_value=0.0, format="%.2f")
    if st.button("Deposit"):
        if acc_no and amount > 0:
            deposit_balance(acc_no, amount)
        else:
            st.warning("Please enter valid details.")
elif menu == "View All Accounts":
    st.header(" All Bank Accounts")
    st.dataframe(st.session_state.accounts)