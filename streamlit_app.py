import streamlit as st

st.title("Stock Simulator")

if "starting_balance" not in st.session_state:
    st.session_state.starting_balance = 10000

if "portfolio_value" not in st.session_state:
    st.session_state.portfolio_value = 0

if "shares" not in st.session_state:
    st.session_state.shares = {}

stocks = {
    "AAPL": 230.00,
    "MSFT": 500.00,
    "AMZN": 220.00,
    "GOOGL": 200.00,
    "NVDA": 180.00
}

st.write("Welcome!")

stock = st.selectbox("What stock would you like to invest in?")

amount = st.number_input("How many shares?")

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

st.subheader("Your Portfolio")

st.write("Your total cash is: $" + st.session_state.starting_balance)

st.write("Your portfolio value is: $" + st.session_state.portfolio_value)

st.write("Your stocks:" + st.session_state.shares)


#buying a stock
    #decrease cash
    #update the portfolio
#display portfolio
#show performance

