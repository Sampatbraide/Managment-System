import streamlit as st

def create_account():  # allows the user to create an account
  
  user = st.text_input("create a username:")
  password = st.text_input("create a password:", type="password")
  
  if st.button("Create account"):
    # if the create account button is pressed it saves the users (username and password) into a file called accounts 
    
    with open("accounts.txt", "a") as file:
      file.write(f"{user},{password}\n")
      st.session_state["current_user"] = user
      
    st.session_state["account"] = True
    st.toast("account created")
    st.session_state["menu"] = False
    st.rerun()

def login_account():  # allows the user to log into an account
  
  user_check = st.text_input("enter username:")
  password_check = st.text_input("enter password:", type="password")
  if st.button("Login"):

    # if the log in button is pressed it opens the accounts file and sets the username and password to a varible
    with open("accounts.txt", "r") as file:
      for line in file:
        user, password = line.strip().split(",")# checks each line of the file

        if user == user_check and password == password_check:
          # if the password and username matches whats in the accounts file it logs you in
          
          st.toast("login successful")
          st.session_state["current_user"] = user_check
          st.session_state["log_in"] = True
          st.session_state["menu"] = False
          st.rerun()
          return
    
        st.toast("login failed") # if it doesnt match this displays


answer = st.radio("",["create account", "login"])


if answer == "create account":
    create_account()
elif answer == "login":
    login_account()
