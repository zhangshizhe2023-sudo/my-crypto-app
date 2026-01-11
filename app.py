import streamlit as st
import pandas as pd
import yfinance as yf  # 👈 这就是你要的新工具

st.set_page_config(page_title="超级财富仪表盘", layout="wide")

st.title("🚀 我的 AI 量化财富中心")

# --- 1. 侧边栏：实时行情 ---
st.sidebar.header("📡 实时市场行情")
assets = {
    "比特币 (BTC)": "BTC-USD",
    "黄金 (Gold)": "GC=F",
    "英伟达 (NVDA)": "NVDA",
    "特斯拉 (Tesla)": "TSLA",   # 👈 新增的
    "白银 (Silver)": "SI=F"     # 👈 新增的
}
selected = st.sidebar.selectbox("选择资产", list(assets.keys()))
symbol = assets[selected]

# 抓取数据
ticker = yf.Ticker(symbol)
history = ticker.history(period="1mo")

if not history.empty:
    current = history['Close'].iloc[-1]
    prev = history['Close'].iloc[-2]
    change = current - prev
    
    st.sidebar.metric(
        label=f"{selected}",
        value=f"${current:,.2f}",
        delta=f"{change:,.2f} ({(change/prev)*100:.2f}%)"
    )
    st.sidebar.line_chart(history['Close'])
else:
    st.sidebar.error("数据加载失败")

# --- 2. 主界面：复利计算 ---
st.header("💰 仕哲的复利预测")
initial = st.number_input("本金", value=10000)
deposit = st.number_input("月定投", value=2000)
years = st.slider("年限", 1, 30, 10)
rate = st.slider("年化收益率", 1, 50, 8)

final_amount = initial
for _ in range(years * 12):
    final_amount = final_amount * (1 + rate/100/12) + deposit

st.subheader(f"{years}年后总资产: ¥{final_amount:,.2f}")
if final_amount > 1000000:
    st.balloons()