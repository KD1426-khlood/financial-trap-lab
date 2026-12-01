
import math
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="The Financial Trap",
    page_icon="💗",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #fff5fa, #f5f0ff, #effbf7);
}
h1, h2, h3 {
    color: #754568 !important;
}
p, label, .stMarkdown {
    color: #514454;
}
div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #ead5e7;
    padding: 18px;
    border-radius: 16px;
    box-shadow: 0 3px 12px rgba(120,70,110,0.08);
}
div.stButton > button {
    background: #d98ab9;
    color: white;
    border-radius: 12px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ---------- TITLE ----------
st.title("💗 THE FINANCIAL TRAP")
st.subheader("Can Mathematics Expose a Financial Illusion?")
st.write(
    "An interactive exploration of the One-Step Binomial "
    "Option Pricing Model."
)

st.divider()

# ---------- INPUTS ----------
st.sidebar.title("🎀 Model Inputs")
st.sidebar.caption("Change the values to explore the model.")

S0 = st.sidebar.number_input("Stock Price (S₀)", value=20.0, min_value=0.01)
K = st.sidebar.number_input("Strike Price (K)", value=21.0, min_value=0.0)
u = st.sidebar.number_input("Up Factor (u)", value=1.10, min_value=0.01)
d = st.sidebar.number_input("Down Factor (d)", value=0.90, min_value=0.01)
r = st.sidebar.number_input("Risk-free Rate (r)", value=0.12)
T = st.sidebar.number_input("Time (years)", value=0.25, min_value=0.01)
market_price = st.sidebar.number_input(
    "Market Quote ($)",
    value=0.900,
    min_value=0.0,
    step=0.001,
    format="%.3f"
)

# ---------- CALCULATIONS ----------
Su = S0 * u
Sd = S0 * d
growth = math.exp(r * T)

if u <= d:
    st.error("The up factor must be greater than the down factor.")
elif not (d < growth < u):
    st.error("No-arbitrage condition is not satisfied: d < e^(rT) < u.")
else:
    fu = max(Su - K, 0)
    fd = max(Sd - K, 0)

    delta = (fu - fd) / (Su - Sd)
    p = (growth - d) / (u - d)
    fair_price = math.exp(-r * T) * (p * fu + (1 - p) * fd)

    difference = market_price - fair_price

    # ---------- RESULTS ----------
    st.header("📊 Model Results")

    c1, c2, c3 = st.columns(3)
    c1.metric("Up Stock Price", f"${Su:.2f}")
    c2.metric("Down Stock Price", f"${Sd:.2f}")
    c3.metric("Fair Option Price", f"${fair_price:.4f}")

    c1, c2 = st.columns(2)
    c1.metric("Delta (Δ)", f"{delta:.4f}")
    c2.metric("Risk-Neutral Probability (p)", f"{p:.4f}")

    st.divider()

    # ---------- FINANCIAL TRAP ----------
    st.header("⚖️ The Financial Trap")

    c1, c2 = st.columns(2)
    c1.metric("Market Quote", f"${market_price:.2f}")
    c2.metric("Market - Fair Value", f"${difference:.4f}")

    if difference > 0.000001:
        st.warning("The option is OVERPRICED in this model.")
    elif difference < -0.000001:
        st.info("The option is UNDERPRICED in this model.")
    else:
        st.success("The option is FAIRLY PRICED in this model.")

    st.caption(
        "The market quote is illustrative, not live market data. "
        "This comparison is based on the assumptions of the model."
    )

    st.divider()

    # ---------- BINOMIAL TREE ----------
    st.header("🌳 One-Step Binomial Tree")

    fig = go.Figure()

    # Branches
    fig.add_trace(go.Scatter(
        x=[0, 1, 1, 0, 1],
        y=[0, 1, 0, 0, -1],
        mode="lines",
        line=dict(color="#bd83b5", width=4),
        hoverinfo="skip",
        showlegend=False
    ))

    # Nodes
    fig.add_trace(go.Scatter(
        x=[0, 1, 1],
        y=[0, 1, -1],
        mode="markers+text",
        marker=dict(
            size=48,
            color=["#d98ab9", "#a7d9c5", "#c9b5e8"],
            line=dict(color="white", width=3)
        ),
        text=[
            f"Today<br>${S0:.2f}",
            f"Up<br>${Su:.2f}",
            f"Down<br>${Sd:.2f}"
        ],
        textposition="middle right",
        textfont=dict(color="#514454", size=13),
        showlegend=False,
        hovertemplate="%{text}<extra></extra>"
    ))

    fig.update_layout(
        height=420,
        plot_bgcolor="rgba(255,255,255,0.65)",
        paper_bgcolor="rgba(255,255,255,0)",
        xaxis=dict(visible=False, range=[-0.3, 1.7]),
        yaxis=dict(visible=False, range=[-1.5, 1.5]),
        margin=dict(l=20, r=20, t=20, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

    c1, c2 = st.columns(2)
    c1.metric("Up Call Payoff", f"${fu:.2f}")
    c2.metric("Down Call Payoff", f"${fd:.2f}")

    st.divider()

    # ---------- FORMULAS ----------
    st.header("🧮 Mathematical Formulas")

    st.latex(r"\Delta = \frac{f_u-f_d}{S_u-S_d}")
    st.latex(r"p = \frac{e^{rT}-d}{u-d}")
    st.latex(r"f = e^{-rT}[pf_u+(1-p)f_d]")

    st.success("Experiment with the inputs and observe how the fair price changes.")

st.divider()
st.caption(
    "THE FINANCIAL TRAP | Educational project | "
    "One-Step Binomial Option Pricing Model"
)
