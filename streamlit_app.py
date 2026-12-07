import streamlit as st

st.title("Stock Simulator")

if "starting_balance" not in st.session_state:
    st.session_state.starting_balance = 10000

if "portfolio_value" not in st.session_state:
    st.session_state.portfolio_value = 0

if "shares" not in st.session_state:
    st.session_state.shares = {}

if "mode" not in st.session_state:
    st.session_state["mode"] = "portfolio"

stocks = {
    "AAPL": 230.00,
    "MSFT": 500.00,
    "AMZN": 220.00,
    "GOOGL": 200.00,
    "NVDA": 180.00
}

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Home", use_container_width=True):
        st.session_state["mode"] = "Home"
        st.rerun()
with col2:
    if st.button("Buy", use_container_width=True):
        st.session_state["mode"] = "Buy"
        st.rerun()
            
with col3:
    if st.button("Performance", use_container_width=True, type = "primary"):
        st.session_state["mode"] = "Performance"
        st.rerun()

if st.session_state["mode"] == "Home":
    st.write("Welcome!")

if st.session_state["mode"] == "Buy":

    st.subheader("Buy Stocks")

    stock = st.selectbox("What stock would you like to invest in?", stocks)

    amount = st.number_input("How many shares?", step=1, min_value=0)

    if st.button("Buy Stock"):

        price = stocks[stock] * amount

        if price <= st.session_state.starting_balance:

            st.session_state.starting_balance -= price
            st.session_state.portfolio_value += price

            if stock in st.session_state.shares:
                st.session_state.shares[stock] += amount
            else:
                st.session_state.shares[stock] = amount

            st.write("Purchase successful!")

        else:
            st.write("You do not have enough money.")

if st.session_state["mode"] == "Performance":

    st.subheader("Your Portfolio")

    st.write("Your total cash is: $" + str(st.session_state.starting_balance))

    st.write("Your portfolio value is: $" + str(st.session_state.portfolio_value))

    st.write("Your stocks: " + str(st.session_state.shares))


#buying a stock
    #decrease cash
    #update the portfolio
#display portfolio
#show performance

