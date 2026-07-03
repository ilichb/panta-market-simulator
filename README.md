# 🎯 PantaMarkets Simulator

> An interactive, real-time simulator for the PantaMarkets pari-mutuel prediction market model on Solana.
> Built for the **PantaMarkets x SuperteamNG Bounty**.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://YOUR-STREAMLIT-URL-HERE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![Solana](https://img.shields.io/badge/Built%20for-Solana-3C1C78)](https://solana.com/)

---

## 🚀 What is this?

This is a **live, interactive simulator** that lets you explore the core mechanics of [PantaMarkets](https://panta.market) — a permissionless prediction market infrastructure on Solana.

Instead of reading about pari-mutuel math, **you play with it**. Adjust liquidity, shares, and trading fees in real time and watch how payouts, creator royalties, and market dynamics change instantly.

### Key Features

- 🎛️ **Real-time pari-mutuel payout calculator**
- 💰 **Creator royalty estimator** (20% of all trading fees)
- 📊 **Dynamic visualizations** (liquidity distribution, payout curves, order book simulation)
- 🔮 **Scenario simulator** — see what happens if your prediction is right
- ⚡ **Zero-code required** — just open the app and explore

---

## 🖼️ Preview

![PantaMarkets Simulator Preview](assets/preview.png)

*(Replace with your own screenshot after deployment)*

---

## 🧠 How PantaMarkets Works

1. **Create** — Anyone can launch a market on any verifiable event for 1 SOL.
2. **Trade** — Users buy YES or NO positions in a primary market, then trade P2P in a secondary order book.
3. **Earn** — Market creators earn **20% of all trading fees** forever after graduation (20 SOL min. liquidity + both sides).
4. **Resolve** — AI agents resolve outcomes transparently. 2-hour dispute window available.
5. **Payout** — Pari-mutuel model: losers pay winners. **Uncapped returns** based on market participation.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| [Streamlit](https://streamlit.io/) | Interactive web app framework |
| [Matplotlib](https://matplotlib.org/) | Data visualization (pie charts, bar charts, curves) |
| [NumPy](https://numpy.org/) | Numerical computations |
| Python 3.9+ | Core language |

---

## 📦 Installation & Local Run

```bash
# Clone the repository
git clone https://github.com/ilichb/panta-market-simulator.git
cd panta-market-simulator

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the simulator
streamlit run simulador_panta.py
```
