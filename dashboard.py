import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page configuration
st.set_page_config(page_title="Liz Supermarket Dashboard", layout="wide")

# Dashboard title
st.title("🛒 Liz Supermarket Dashboard")
st.markdown("#### Sales Analytics | 2023 – 2025")
st.markdown("---")

# Load data - Simplified
@st.cache_data
def load_data():
    np.random.seed(42)
    
    stores = ["Downtown", "Westside", "Eastside", "South Mall", "Northgate"]
    categories = ["Fresh Produce", "Dairy & Eggs", "Meat & Seafood", "Beverages", "Snacks", "Household"]
    years = [2023, 2024, 2025]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    
    data = []
    
    for year in years:
        growth = 1 + (year - 2023) * 0.12
        
        for month in months:
            if month in ["Dec", "Apr"]:
                season = 1.4
            elif month in ["Jan", "Feb"]:
                season = 0.8
            else:
                season = 1.0
            
            for store in stores:
                if store == "Downtown":
                    store_factor = 1.3
                elif store == "Westside":
                    store_factor = 1.1
                else:
                    store_factor = 0.9
                
                for category in categories:
                    sales = np.random.uniform(5000, 15000) * growth * season * store_factor
                    profit = sales * np.random.uniform(0.15, 0.30)
                    
                    if year == 2023:
                        payment = np.random.choice(["Cash", "M-Pesa", "Card"], p=[0.4, 0.4, 0.2])
                    elif year == 2024:
                        payment = np.random.choice(["Cash", "M-Pesa", "Card"], p=[0.3, 0.5, 0.2])
                    else:
                        payment = np.random.choice(["Cash", "M-Pesa", "Card"], p=[0.2, 0.55, 0.25])
                    
                    data.append({
                        "Year": year,
                        "Month": month,
                        "Store": store,
                        "Category": category,
                        "Sales": round(sales, 2),
                        "Profit": round(profit, 2),
                        "Profit_Margin": round(profit / sales * 100, 1),
                        "Payment_Method": payment,
                        "Payment_Type": "Cash" if payment == "Cash" else "Non-Cash"
                    })
    
    return pd.DataFrame(data)

# Load data
df = load_data()

# Sidebar Filters
st.sidebar.header("🔍 Filter Dashboard")

years = st.sidebar.multiselect("Select Year(s)", df["Year"].unique(), default=[2023, 2024, 2025])
df_filtered = df[df["Year"].isin(years)]

stores = st.sidebar.multiselect("Select Store(s)", df["Store"].unique(), default=df["Store"].unique())
df_filtered = df_filtered[df_filtered["Store"].isin(stores)]

categories = st.sidebar.multiselect("Select Category", df["Category"].unique(), default=df["Category"].unique())
df_filtered = df_filtered[df_filtered["Category"].isin(categories)]

# Key Metrics
st.header("📊 Supermarket Overview")

col1, col2, col3, col4 = st.columns(4)

total_sales = df_filtered["Sales"].sum()
total_profit = df_filtered["Profit"].sum()
avg_margin = df_filtered["Profit_Margin"].mean()
cash_pct = (df_filtered[df_filtered["Payment_Type"] == "Cash"]["Sales"].sum() / total_sales * 100) if total_sales > 0 else 0

with col1:
    st.metric("💰 Total Sales", f"KES {total_sales/1e6:.1f}M")
with col2:
    st.metric("💵 Total Profit", f"KES {total_profit/1e6:.1f}M")
with col3:
    st.metric("📈 Profit Margin", f"{avg_margin:.1f}%")
with col4:
    st.metric("💳 Digital Payments", f"{100-cash_pct:.0f}% of sales")

st.markdown("---")

# Tabs
tab1, tab2, tab3 = st.tabs(["📈 Sales Trends", "🏪 Store Performance", "💳 Payment Analytics"])

# TAB 1: Sales Trends
with tab1:
    st.subheader("Monthly Sales Trend")
    
    monthly_sales = df_filtered.groupby(["Year", "Month"])["Sales"].sum().reset_index()
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    monthly_sales["Month"] = pd.Categorical(monthly_sales["Month"], categories=month_order, ordered=True)
    monthly_sales = monthly_sales.sort_values(["Year", "Month"])
    
    fig1 = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        color="Year",
        title="Monthly Sales Trend",
        markers=True
    )
    st.plotly_chart(fig1, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        category_sales = df_filtered.groupby("Category")["Sales"].sum().sort_values(ascending=False).reset_index()
        
        fig2 = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            title="Sales by Category",
            color="Sales",
            text_auto=True
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    with col2:
        yearly_sales = df_filtered.groupby("Year")["Sales"].sum().reset_index()
        
        fig3 = px.bar(
            yearly_sales,
            x="Year",
            y="Sales",
            title="Yearly Sales Comparison",
            text_auto=True,
            color="Sales"
        )
        st.plotly_chart(fig3, use_container_width=True)

# TAB 2: Store Performance
with tab2:
    st.subheader("Store Performance")
    
    store_sales = df_filtered.groupby(["Year", "Store"])["Sales"].sum().reset_index()
    
    fig4 = px.bar(
        store_sales,
        x="Store",
        y="Sales",
        color="Year",
        title="Sales by Store",
        barmode="group",
        text_auto=True
    )
    st.plotly_chart(fig4, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        store_margin = df_filtered.groupby("Store")["Profit_Margin"].mean().reset_index()
        
        fig5 = px.bar(
            store_margin,
            x="Store",
            y="Profit_Margin",
            title="Profit Margin by Store (%)",
            color="Profit_Margin",
            text_auto=True
        )
        st.plotly_chart(fig5, use_container_width=True)
    
    with col2:
        # Store ranking
        store_2025 = df_filtered[df_filtered["Year"] == 2025].groupby("Store")["Sales"].sum().reset_index()
        store_2025 = store_2025.sort_values("Sales", ascending=False)
        
        fig6 = px.bar(
            store_2025,
            x="Store",
            y="Sales",
            title="Store Ranking (2025)",
            color="Sales",
            text_auto=True
        )
        st.plotly_chart(fig6, use_container_width=True)

# TAB 3: Payment Analytics
with tab3:
    st.subheader("Payment Method Trends")
    
    payment_trend = df_filtered.groupby(["Year", "Payment_Method"])["Sales"].sum().reset_index()
    
    fig7 = px.bar(
        payment_trend,
        x="Year",
        y="Sales",
        color="Payment_Method",
        title="Payment Method Trends",
        barmode="group"
    )
    st.plotly_chart(fig7, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        payment_2025 = df_filtered[df_filtered["Year"] == 2025].groupby("Payment_Method")["Sales"].sum()
        
        fig8 = px.pie(
            values=payment_2025.values,
            names=payment_2025.index,
            title="Payment Distribution (2025)",
            hole=0.3
        )
        st.plotly_chart(fig8, use_container_width=True)
    
    with col2:
        cash_vs_non = df_filtered.groupby(["Year", "Payment_Type"])["Sales"].sum().reset_index()
        
        fig9 = px.area(
            cash_vs_non,
            x="Year",
            y="Sales",
            color="Payment_Type",
            title="Cash vs Non-Cash Trend",
            markers=True
        )
        st.plotly_chart(fig9, use_container_width=True)

# Insights
st.markdown("---")
st.subheader("📊 Key Insights")

col1, col2 = st.columns(2)

with col1:
    st.info("**🏆 Top Performing Store**")
    top_store = store_2025.iloc[0]["Store"] if not store_2025.empty else "N/A"
    st.metric("Best Store", top_store)

    st.info("**📈 Best Category**")
    top_category = category_sales.iloc[0]["Category"] if not category_sales.empty else "N/A"
    st.metric("Top Category", top_category)

with col2:
    st.info("**💳 Digital Payment Growth**")
    digital_2023 = df_filtered[df_filtered["Year"] == 2023]["Payment_Type"].value_counts().get("Non-Cash", 0)
    digital_2025 = df_filtered[df_filtered["Year"] == 2025]["Payment_Type"].value_counts().get("Non-Cash", 0)
    growth = ((digital_2025 - digital_2023) / digital_2023 * 100) if digital_2023 > 0 else 0
    st.metric("Digital Payment Growth", f"{growth:.0f}%")

    st.info("**📊 Seasonal Peak**")
    seasonal = df_filtered.groupby("Month")["Sales"].sum().reset_index()
    peak_month = seasonal.iloc[seasonal["Sales"].argmax()]["Month"] if not seasonal.empty else "N/A"
    st.metric("Best Month", peak_month)

# Data Download
st.markdown("---")
st.subheader("📎 Download Data")

csv = df_filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download Sales Data as CSV", csv, "liz_supermarket_sales.csv", "text/csv")

with st.expander("View Raw Data"):
    st.dataframe(df_filtered, use_container_width=True)

# Footer
st.markdown("---")
st.caption("📌 Liz Supermarket Dashboard | 2023-2025")
