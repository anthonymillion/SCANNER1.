import streamlit as st
from modules.econ_events import get_economic_signals
from modules.cot_fetcher import get_cot_data
from modules.options_flow import get_options_flow

def render():
    st.set_page_config(layout="wide")
    st.title("AI Sentiment Scanner (LIVE)")

    assets = ["SP500", "USDJPY", "EURUSD", "XAUUSD", "BTCUSD", "USOIL"]
    for asset in assets:
        st.subheader(asset)
        signals = get_economic_signals(asset)
        cot = get_cot_data(asset)
        flow = get_options_flow(asset)
        driver = f"{signals}\n{cot}\n{flow}".strip()
        if driver:
            st.code(driver)
        else:
            st.write("—")

if __name__ == "__main__":
    render()
