
import streamlit as st
import math

st.set_page_config(page_title="Financial Trap Lab", page_icon="💗")

st.title("💗 THE FINANCIAL TRAP")
st.subheader("Can Mathematics Expose a Financial Illusion?")
st.write("Explore the One-Step Binomial Option Pricing Model.")

st.sidebar.header("Model Inputs")

S0 = st.sidebar.number_input("Stock Price (S₀)", value=20.0)
K = st.sidebar.number_input("Strike Price (K)", value=21.0)
u = st.sidebar.number_input("Up Factor (u)", value=1.10)
d = st.sidebar.number_input("Down Factor (d)", value=0.90)
r = st.sidebar.number_input("Risk-free Rate (r)", value=0.12)
T = st.sidebar.number_input("Time (years)", value=0.25)
market_price = st.sidebar.number_input("Market Quote ($)", value=0.90)

if S0 > 0 and K >= 0 and T > 0 and 0 < d < u:
    Su = S0 * u
    Sd = S0 * d

    fu = max(Su - K, 0)
    fd = max(Sd - K, 0)

    growth = math.exp(r * T)

    if d < growth < u:
        delta = (fu - fd) / (Su - Sd)
        p = (growth - d) / (u - d)
        fair_price = math.exp(-r * T) * (p * fu + (1-p) * fd)

        st.header("📊 Results")

        col1, col2 = st.columns(2)
        col1.metric("Up Stock Price", f"${Su:.2f}")
        col2.metric("Down Stock Price", f"${Sd:.2f}")

        col1, col2 = st.columns(2)
        col1.metric("Up Payoff", f"${fu:.2f}")
        col2.metric("Down Payoff", f"${fd:.2f}")

        col1, col2 = st.columns(2)
        col1.metric("Delta (Δ)", f"{delta:.4f}")
        col2.metric("Risk-Neutral Probability (p)", f"{p:.4f}")

        st.success(f"Fair Option Price: ${fair_price:.4f}")

        st.header("⚖️ The Financial Trap")

        difference = market_price - fair_price
        st.metric("Market Quote", f"${market_price:.2f}")
        st.metric("Difference", f"${difference:.4f}")

        if difference > 0:
            st.warning("The option is OVERPRICED in this model.")
        elif difference < 0:
            st.info("The option is UNDERPRICED in this model.")
        else:
            st.success("The option is fairly priced in this model.")

        st.header("🌳 One-Step Binomial Tree")
        st.write(f"**Today:** ${S0:.2f}")
        st.write(f"↗ Up: ${Su:.2f} | Call payoff: ${fu:.2f}")
        st.write(f"↘ Down: ${Sd:.2f} | Call payoff: ${fd:.2f}")

        st.caption("Educational model only. The market quote is illustrative, not live market data.")
    else:
        st.error("No-arbitrage condition is not satisfied: d < e^(rT) < u.")
else:
    st.error("Please enter valid model inputs.")
