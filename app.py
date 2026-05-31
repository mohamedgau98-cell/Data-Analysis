import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 0. CONFIGURATION & THEME
st.set_page_config(
    page_title="YOLO-Style Sales Analytics",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for high-end UI styling
st.markdown("""
<div style="
    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    text-align: center;
    color: white;
    margin-bottom: 25px;
">
    <h1 style="margin: 0; font-size: 2.5rem; font-weight: 700;">🦋 SUPERMARKET SALES DASHBOARD ANALYSIS</h1>
    <p style="margin: 5px 0 0 0; opacity: 0.9; font-size: 1.1rem;">High-performance analytical interface for supermarket sales deployment</p>
</div>
""", unsafe_allow_html=True)



# 1. DATA COLLECTION & CLEANING (Step 1 & 2)
@st.cache_data
def load_and_preprocess_data():
    # Njia kamili inayoelekeza kwenye folda lako jipya la Data_Analysis_Learning
    df = pd.read_csv(r'C:\Users\MOHAMED\Desktop\Data_Analysis_Learning\sales.csv')
    df = df.drop_duplicates()
    return df

sales_df = load_and_preprocess_data()

# 3. DATA TRANSFORMATION (Step 3 - Feature Engineering)
sales_df['net_price_before_tax'] = sales_df['total_price'] - sales_df['tax']


# SIDEBAR FILTERS (Control Panel)
st.sidebar.title("⚡ Control Panel")
st.sidebar.markdown("Use filters below to adjust analytics in real-time.")
st.sidebar.markdown("---")

all_cities = sales_df['city'].unique().tolist()
selected_cities = st.sidebar.multiselect("🏙️ Select Cities", options=all_cities, default=all_cities)

all_customer_types = sales_df['customer_type'].unique().tolist()
selected_customer_types = st.sidebar.multiselect("👥 Customer Types", options=all_customer_types, default=all_customer_types)

# Apply filters
filtered_df = sales_df[
    (sales_df['city'].isin(selected_cities)) & 
    (sales_df['customer_type'].isin(selected_customer_types))
]


# 4. KEY PERFORMANCE METRICS (Step 4 - KPI Blocks)
total_revenue = filtered_df['total_price'].sum()
total_items = filtered_df['quantity'].sum()
avg_points = filtered_df['reward_points'].mean()

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="💰 TOTAL REVENUE", value=f"${total_revenue:,.2f}")
with col2:
    st.metric(label="📦 QUANTITY SOLD", value=f"{total_items:,} Units")
with col3:
    st.metric(label="⭐ AVG REWARD POINTS", value=f"{avg_points:.1f} pts")

st.markdown("<br>", unsafe_allow_html=True)


# 6. ADVANCED DATA VISUALIZATION (Step 6 - Refined Modern Charts)
chart_col1, chart_col2 = st.columns(2)

# Set clean aesthetic style for visualizations
sns.set_style("white")
plt.rcParams['font.family'] = 'sans-serif'

with chart_col1:
    st.subheader("📊 Revenue Performance by Product Category")
    category_revenue = filtered_df.groupby('product_category')['total_price'].sum().sort_values(ascending=True)
    
    fig1, ax1 = plt.subplots(figsize=(8, 4.5))
    sns.barplot(x=category_revenue.values, y=category_revenue.index, palette='Blues_r', ax=ax1)
    ax1.set_xlabel("Revenue ($)", fontsize=10, fontweight='bold', color="#4A4A4A")
    ax1.set_ylabel("", fontsize=10)
    sns.despine(left=True, bottom=True)
    st.pyplot(fig1)

with chart_col2:
    st.subheader("👥 Gender Demographics Share")
    gender_counts = filtered_df['gender'].value_counts()
    
    fig2, ax2 = plt.subplots(figsize=(6, 4.5))
    colors = ['#2b5c8f', "#d92424"]
    ax2.pie(gender_counts.values, labels=gender_counts.index, autopct='%1.1f%%', 
            startangle=90, colors=colors, wedgeprops=dict(width=0.4, edgecolor='w'),
            textprops={'fontsize': 11, 'fontweight': 'bold'})
    st.pyplot(fig2)


# 7. INTERPRETATION & RAW DATA VIEW (Step 7)
st.markdown("---")
with st.expander("🦒 View Live Filtered Dataset Records"):
    st.dataframe(filtered_df, use_container_width=True)