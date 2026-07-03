import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="PantaMarkets Simulator", page_icon="🎯", layout="wide")

# Custom CSS Panta style
st.markdown("""
<style>
    .main { background-color: #0a0a0a; color: white; }
    .stSlider > div > div > div { color: #00FFA3; }
    h1 { color: #00FFA3; font-family: 'Inter', sans-serif; }
    h2 { color: #FF6B6B; }
    .stButton>button { background-color: #00FFA3; color: black; font-weight: bold; }
    .metric-card { background-color: #111111; padding: 20px; border-radius: 10px; border: 1px solid #333; }
</style>
""", unsafe_allow_html=True)

st.title("🎯 PantaMarkets Simulator")
st.subheader("Understand the pari-mutuel model, fees, and payouts in real time")
st.markdown("---")

# Sidebar - Market parameters
st.sidebar.header("⚙️ Market Configuration")

question = st.sidebar.text_input("📋 Market question", 
                                "Will SOL hit $200 before August?")

liquidity_yes = st.sidebar.slider("💚 YES Liquidity (SOL)", 1.0, 500.0, 50.0, 1.0)
liquidity_no = st.sidebar.slider("❌ NO Liquidity (SOL)", 1.0, 500.0, 30.0, 1.0)

shares_yes = st.sidebar.slider("🎫 YES Shares issued", 1, 1000, 100)
shares_no = st.sidebar.slider("🎫 NO Shares issued", 1, 1000, 200)

trading_fee = st.sidebar.slider("📊 Trading fee (%)", 0.5, 5.0, 2.0, 0.5) / 100
creator_commission = 0.20  # 20% fixed per Panta

# Pari-mutuel calculations
total_liquidity = liquidity_yes + liquidity_no

if shares_yes > 0:
    payout_yes = total_liquidity / shares_yes
else:
    payout_yes = 0

if shares_no > 0:
    payout_no = total_liquidity / shares_no
else:
    payout_no = 0

# Estimated fees (based on hypothetical daily trading volume)
estimated_daily_volume = (liquidity_yes + liquidity_no) * 0.5  # Assume 50% daily turnover
daily_fee = estimated_daily_volume * trading_fee
creator_daily_income = daily_fee * creator_commission

# Main layout
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("💰 Total Liquidity", f"{total_liquidity:.2f} SOL")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("💚 YES Payout per share", f"{payout_yes:.3f} SOL")
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("❌ NO Payout per share", f"{payout_no:.3f} SOL")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

# Liquidity distribution chart
st.header("📊 Liquidity Distribution & Payouts")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    # Pie chart of liquidity
    fig1, ax1 = plt.subplots(figsize=(6, 6))
    labels = ['YES', 'NO']
    sizes = [liquidity_yes, liquidity_no]
    colors = ['#00FFA3', '#FF6B6B']
    explode = (0.05, 0.05)
    
    ax1.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
            shadow=True, startangle=90, textprops={'color': 'white', 'fontsize': 12})
    ax1.set_title('Liquidity Distribution', color='white', fontsize=14, fontweight='bold')
    fig1.patch.set_facecolor('#0a0a0a')
    ax1.set_facecolor('#0a0a0a')
    st.pyplot(fig1)

with col_chart2:
    # Bar chart of payouts
    fig2, ax2 = plt.subplots(figsize=(6, 6))
    categories = ['YES', 'NO']
    payouts = [payout_yes, payout_no]
    colors_bar = ['#00FFA3', '#FF6B6B']
    
    bars = ax2.bar(categories, payouts, color=colors_bar, alpha=0.8, edgecolor='white', linewidth=2)
    ax2.set_ylabel('SOL per share', color='white', fontsize=12)
    ax2.set_title('Pari-Mutuel Payout Per Share', color='white', fontsize=14, fontweight='bold')
    ax2.set_facecolor('#0a0a0a')
    fig2.patch.set_facecolor('#0a0a0a')
    ax2.tick_params(colors='white')
    ax2.grid(True, alpha=0.2, axis='y')
    
    for bar, val in zip(bars, payouts):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                f'{val:.3f} SOL', ha='center', va='bottom', color='white', fontweight='bold')
    
    st.pyplot(fig2)

st.markdown("---")

# Creator earnings simulation
st.header("👑 Creator Earnings (20% of fees)")

st.info(f"""
**Creator royalty model:**

- Trading fee: **{trading_fee*100:.1f}%**
- Creator commission: **20% of all fees**
- Estimated daily volume: **{estimated_daily_volume:.2f} SOL** (based on current liquidity)
- **Estimated daily income: {creator_daily_income:.3f} SOL**
- **Estimated monthly income: {creator_daily_income * 30:.2f} SOL**

💡 *These earnings are passive and continue as long as the market has activity.*
""")

# What-if scenario
st.header("🔮 Scenario Simulator")

st.markdown(f"""
**What if the outcome is YES and you bought 10 shares?**

- Investment: 10 shares × entry price (varies by purchase timing)
- **Gross return: 10 × {payout_yes:.3f} = {10 * payout_yes:.3f} SOL**
- **Gross ROI: {((10 * payout_yes) / 10 - 1) * 100:.1f}%** (simplified, assuming ~1 SOL entry price)

⚠️ *Note: Actual entry price depends on when you bought along the bonding curve.*
""".format(payout_yes=payout_yes))

st.markdown("---")
st.caption("🚀 Simulator built for the PantaMarkets x SuperteamNG bounty | panta.market")
