import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# 1. Page Configuration
st.set_page_config(page_title="SteadyPay India", layout="wide")

# 2. Custom CSS for "Glassmorphism" UI (Works in Dark & Light Mode)
st.markdown("""
    <style>
    /* Main Background adjustments */
    .stApp {
        background-color: #0E1117;
    }
    
    /* Custom Metric Card Styling to ensure text is ALWAYS visible */
    .metric-card {
        background-color: #262730;
        border: 1px solid #41444C;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.5);
        text-align: center;
    }
    .metric-label {
        color: #B2B5BE;
        font-size: 14px;
        font-weight: 500;
        margin-bottom: 5px;
    }
    .metric-value {
        color: #FFFFFF;
        font-size: 28px;
        font-weight: 700;
    }
    .metric-delta {
        color: #00CC96; /* Green for positive vibes */
        font-size: 12px;
    }
    
    /* Highlight the sidebar */
    [data-testid="stSidebar"] {
        background-color: #161920;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Header
st.title("🇮🇳 SteadyPay: India Gig-Worker Shield")
st.markdown("### Interactive Financial Logic Engine")
st.write("This simulation demonstrates how the **Income Smoothing Algorithm** protects a delivery partner (e.g., Swiggy/Zomato) during low-earning months.")

# 4. Sidebar Inputs (Indian Context)
st.sidebar.header("⚙️ Simulation Parameters")
st.sidebar.write("Adjust variables to test the algorithm:")

target_income = st.sidebar.slider("Minimum Guaranteed Salary (₹)", 15000, 40000, 25000, step=500)
avg_gig_income = st.sidebar.slider("Avg. Monthly Earnings (₹)", 10000, 50000, 28000, step=500)
volatility_factor = st.sidebar.slider("Market Volatility (%)", 10, 60, 30)

# 5. The "Backend Magic" (Logic Engine)
# Logic: We simulate 6 months. If earnings < target, we Top-Up. If earnings > target, we recover slightly.
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
np.random.seed(42) # Fixed seed for consistent demo

# Generate Volatile Income
raw_income = []
for _ in range(6):
    # Random fluctuation based on volatility slider
    fluctuation = np.random.uniform(-volatility_factor/100, volatility_factor/100)
    income = avg_gig_income * (1 + fluctuation)
    raw_income.append(int(income))

# Calculate Smoothing
smoothed_income = []
top_ups = []
wallet_balance = 0 # Track how much SteadyPay has lent

for inc in raw_income:
    if inc < target_income:
        # User earned LESS than target -> SteadyPay Adds Money
        shortfall = target_income - inc
        smoothed_income.append(target_income)
        top_ups.append(shortfall)
        wallet_balance -= shortfall # Company lends money
    else:
        # User earned MORE -> No Top-up (User keeps extra, or pays back logic could go here)
        smoothed_income.append(inc)
        top_ups.append(0)

total_top_up_given = sum(top_ups)
credit_health = "Excellent" if total_top_up_given < (avg_gig_income * 2) else "Moderate Risk"

# 6. UI: Custom Metric Cards (Using HTML to guarantee looks)
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TARGET MONTHLY INCOME</div>
            <div class="metric-value">₹{target_income:,}</div>
            <div class="metric-delta">Guaranteed Baseline</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TOTAL PROTECTION GIVEN</div>
            <div class="metric-value" style="color: #FF4B4B;">+ ₹{total_top_up_given:,}</div>
            <div class="metric-delta">Injections during low months</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">ALGORITHMIC CREDIT SCORE</div>
            <div class="metric-value" style="color: #00CC96;">{credit_health}</div>
            <div class="metric-delta">Based on repayment probability</div>
        </div>
    """, unsafe_allow_html=True)

st.write("---")

# 7. Visualization (Plotly)
fig = go.Figure()

# Raw Volatile Income (Red/Danger)
fig.add_trace(go.Scatter(
    x=months, y=raw_income, 
    mode='lines+markers',
    name='Actual Volatile Earnings',
    line=dict(color='#FF4B4B', width=2, dash='dot'),
    marker=dict(size=8)
))

# Smoothed Income (Green/Safe)
fig.add_trace(go.Scatter(
    x=months, y=smoothed_income, 
    mode='lines+markers',
    name='SteadyPay Stabilized Income',
    line=dict(color='#00CC96', width=4),
    fill='tonexty', # Fills area between traces
    fillcolor='rgba(0, 204, 150, 0.1)'
))

# Threshold Line
fig.add_trace(go.Scatter(
    x=months, y=[target_income]*6,
    mode='lines',
    name='Minimum Guarantee',
    line=dict(color='white', width=1, dash='dash')
))

fig.update_layout(
    title="<b>Impact Analysis:</b> Real Income vs. Stabilized Income",
    xaxis_title="Fiscal Period (2025)",
    yaxis_title="Monthly Earnings (INR ₹)",
    template="plotly_dark",
    legend=dict(orientation="h", y=1.1),
    margin=dict(l=20, r=20, t=50, b=20),
    height=450
)

st.plotly_chart(fig, width='stretch')

# 8. Data Table for Transparency
with st.expander("🔎 View Detailed Transaction Log"):
    df = pd.DataFrame({
        "Month": months,
        "Actual Earnings": [f"₹{x:,}" for x in raw_income],
        "SteadyPay Top-Up": [f"₹{x:,}" for x in top_ups],
        "Final Take-Home": [f"₹{x:,}" for x in smoothed_income]
    })
    st.dataframe(df, width='stretch')