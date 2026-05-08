import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(page_title="Liz Supermarket Dashboard", layout="wide")

# Dashboard title
st.title("🛒 Liz Supermarket Dashboard")
st.markdown("#### Sales Analytics | Inventory Management | Customer Insights | 2023 – 2025")
st.markdown("---")

# Load data
@st.cache_data
def load_supermarket_data():
    np.random.seed(42)
    
    # Store locations
    stores = ["Downtown", "Westside", "Eastside", "South Mall", "Northgate"]
    
    # Product categories
    categories = {
        "Fresh Produce": ["Tomatoes", "Onions", "Potatoes", "Cabbage", "Kale", "Carrots", "Apples", "Bananas", "Oranges"],
        "Dairy & Eggs": ["Milk", "Yogurt", "Cheese", "Butter", "Eggs", "Cream"],
        "Meat & Seafood": ["Beef", "Chicken", "Pork", "Fish", "Sausages", "Bacon"],
        "Beverages": ["Soda", "Juice", "Water", "Coffee", "Tea", "Energy Drinks"],
        "Snacks": ["Chips", "Biscuits", "Candy", "Chocolate", "Nuts"],
        "Household": ["Detergent", "Soap", "Tissue", "Cleaning Supplies", "Bleach"],
        "Grains & Cereals": ["Rice", "Maize Flour", "Wheat Flour", "Pasta", "Bread"],
        "Personal Care": ["Shampoo", "Toothpaste", "Soap", "Deodorant", "Lotion"],
        "Frozen Foods": ["Frozen Veggies", "Ice Cream", "Frozen Meat", "Fries"]
    }
    
    # Payment methods
    payment_methods = ["Cash", "M-Pesa", "Card", "Bank Transfer"]
    
    years = [2023, 2024, 2025]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    
    data = []
    
    for year in years:
        growth = 1 + (year - 2023) * 0.12  # 12% annual growth
        
        for month in months:
            # Seasonal factors
            if month in ["Dec", "Apr"]:
                season = 1.4  # Christmas and Easter peak
            elif month in ["Jan", "Feb"]:
                season = 0.8  # Post-holiday low
            else:
                season = 1.0
            
            for store in stores:
                # Store popularity factor
                if store == "Downtown":
                    store_factor = 1.3
                elif store == "Westside":
                    store_factor = 1.1
                elif store == "Eastside":
                    store_factor = 0.9
                else:
                    store_factor = 1.0
                
                for category, products in categories.items():
                    for product in products[:2]:  # 2 products per category
                        # Base sales
                        if category == "Fresh Produce":
                            base_sales = np.random.uniform(5000, 15000)
                        elif category == "Dairy & Eggs":
                            base_sales = np.random.uniform(4000, 12000)
                        elif category == "Meat & Seafood":
                            base_sales = np.random.uniform(8000, 20000)
                        else:
                            base_sales = np.random.uniform(3000, 10000)
                        
                        # Apply factors
                        sales = base_sales * growth * season * store_factor * np.random.uniform(0.9, 1.1)
                        
                        # Quantity sold
                        if product in ["Rice", "Maize Flour", "Sugar"]:
                            quantity = int(sales / np.random.uniform(100, 200))
                        elif product in ["Milk", "Soda", "Juice"]:
                            quantity = int(sales / np.random.uniform(50, 100))
                        else:
                            quantity = int(sales / np.random.uniform(150, 300))
                        
                        # Price per unit
                        price_per_unit = sales / quantity if quantity > 0 else 0
                        
                        # Payment method distribution (changes over years)
                        if year == 2023:
                            payment = np.random.choice(payment_methods, p=[0.4, 0.35, 0.15, 0.10])
                        elif year == 2024:
                            payment = np.random.choice(payment_methods, p=[0.3, 0.4, 0.2, 0.10])
                        else:
                            payment = np.random.choice(payment_methods, p=[0.25, 0.45, 0.2, 0.10])
                        
                        # Profit margin
                        margin = np.random.uniform(0.15, 0.35)
                        profit = sales * margin
                        
                        data.append({
                            "Year": year,
                            "Month": month,
                            "Store": store,
                            "Category": category,
                            "Product": product,
                            "Sales": round(sales, 2),
                            "Quantity": quantity,
                            "Price_Per_Unit": round(price_per_unit, 2),
                            "Payment_Method": payment,
                            "Payment_Type": "Cash" if payment == "Cash" else "Non-Cash",
                            "Profit": round(profit, 2),
                            "Profit_Margin": round(margin * 100, 1)
                        })
    
    return pd.DataFrame(data)

# Inventory data
@st.cache_data
def load_inventory_data():
    products = ["Milk", "Bread", "Sugar", "Rice", "Cooking Oil", "Soap", "Detergent", "Maize Flour"]
    stores = ["Downtown", "Westside", "Eastside", "South Mall", "Northgate"]
    
    inventory_data = []
    
    for product in products:
        for store in stores:
            stock_level = np.random.randint(500, 5000)
            reorder_level = np.random.randint(200, 800)
            days_until_out = np.random.randint(3, 20)
            
            inventory_data.append({
                "Product": product,
                "Store": store,
                "Current_Stock": stock_level,
                "Reorder_Level": reorder_level,
                "Days_Until_Out": days_until_out,
                "Stock_Status": "Critical" if stock_level < reorder_level else "Adequate" if stock_level < reorder_level * 2 else "Excess"
            })
    
    return pd.DataFrame(inventory_data)

# Load data
df = load_supermarket_data()
df_inventory = load_inventory_data()

# Calculate summary metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
avg_margin = df["Profit_Margin"].mean()
cash_sales = df[df["Payment_Type"] == "Cash"]["Sales"].sum()
non_cash_sales = df[df["Payment_Type"] == "Non-Cash"]["Sales"].sum()

# Sidebar Filters
st.sidebar.header("🔍 Filter Dashboard")

# Year filter
years = st.sidebar.multiselect("Select Year(s)", df["Year"].unique(), default=[2023, 2024, 2025])
df_filtered = df[df["Year"].isin(years)]

# Store filter
stores = st.sidebar.multiselect("Select Store(s)", df["Store"].unique(), default=df["Store"].unique())
df_filtered = df_filtered[df_filtered["Store"].isin(stores)]

# Category filter
categories = st.sidebar.multiselect("Select Category", df["Category"].unique(), default=df["Category"].unique())
df_filtered = df_filtered[df_filtered["Category"].isin(categories)]

# Payment type filter
payment_types = st.sidebar.multiselect("Select Payment Type", ["Cash", "Non-Cash"], default=["Cash", "Non-Cash"])
df_filtered = df_filtered[df_filtered["Payment_Type"].isin(payment_types)]

# Key Metrics
st.header("📊 Supermarket Overview")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("💰 Total Sales", f"KES {total_sales/1e6:.1f}M")
with col2:
    st.metric("💵 Total Profit", f"KES {total_profit/1e6:.1f}M")
with col3:
    st.metric("📦 Total Units Sold", f"{total_quantity/1000:.0f}K")
with col4:
    st.metric("📈 Avg Profit Margin", f"{avg_margin:.1f}%")
with col5:
    st.metric("💳 Cash vs Non-Cash", f"{non_cash_sales/1e6:.0f}M", delta="Digital")

st.markdown("---")

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Sales Analytics",
    "🏪 Store Performance",
    "📦 Inventory Management",
    "💳 Payment Trends",
    "📊 Insights & Reports"
])

# ==============================
# TAB 1: Sales Analytics
# ==============================
with tab1:
    st.subheader("Sales Performance Overview")
    
    # Monthly sales trend
    monthly_sales = df_filtered.groupby(["Year", "Month"])["Sales"].sum().reset_index()
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    monthly_sales["Month_Num"] = monthly_sales["Month"].apply(lambda x: month_order.index(x))
    monthly_sales = monthly_sales.sort_values(["Year", "Month_Num"])
    
    fig1 = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        color="Year",
        title="Monthly Sales Trend (KES)",
        markers=True
    )
    st.plotly_chart(fig1, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Sales by category
        category_sales = df_filtered.groupby("Category")["Sales"].sum().sort_values(ascending=False).reset_index()
        
        fig2 = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            title="Sales by Product Category",
            color="Sales",
            text_auto=True
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    with col2:
        # Top products
        product_sales = df_filtered.groupby("Product")["Sales"].sum().nlargest(10).reset_index()
        
        fig3 = px.bar(
            product_sales,
            x="Sales",
            y="Product",
            orientation="h",
            title="Top 10 Products by Sales",
            color="Sales"
        )
        st.plotly_chart(fig3, use_container_width=True)
    
    # Yearly comparison
    st.subheader("Year-over-Year Growth")
    yearly_sales = df_filtered.groupby("Year")["Sales"].sum().reset_index()
    yearly_sales["Growth"] = yearly_sales["Sales"].pct_change() * 100
    
    fig4 = px.bar(
        yearly_sales,
        x="Year",
        y="Sales",
        title="Yearly Sales Comparison",
        text_auto=True,
        color="Sales"
    )
    st.plotly_chart(fig4, use_container_width=True)

# ==============================
# TAB 2: Store Performance
# ==============================
with tab2:
    st.subheader("Store Performance Analysis")
    
    # Store comparison
    store_sales = df_filtered.groupby(["Year", "Store"])["Sales"].sum().reset_index()
    
    fig5 = px.bar(
        store_sales,
        x="Store",
        y="Sales",
        color="Year",
        title="Sales by Store",
        barmode="group",
        text_auto=True
    )
    st.plotly_chart(fig5, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Store profit margins
        store_margin = df_filtered.groupby("Store")["Profit_Margin"].mean().reset_index()
        
        fig6 = px.bar(
            store_margin,
            x="Store",
            y="Profit_Margin",
            title="Average Profit Margin by Store (%)",
            color="Profit_Margin",
            text_auto=True
        )
        st.plotly_chart(fig6, use_container_width=True)
    
    with col2:
        # Store product mix
        store_category = df_filtered.groupby(["Store", "Category"])["Sales"].sum().reset_index()
        store_category = store_category[store_category["Store"].isin(stores[:3])]
        
        fig7 = px.bar(
            store_category,
            x="Category",
            y="Sales",
            color="Store",
            title="Product Mix by Store",
            barmode="group"
        )
        st.plotly_chart(fig7, use_container_width=True)
    
    # Store ranking
    st.subheader("Store Performance Ranking (2025)")
    store_2025 = df_filtered[df_filtered["Year"] == 2025].groupby("Store").agg({
        "Sales": "sum",
        "Profit": "sum",
        "Profit_Margin": "mean"
    }).reset_index()
    store_2025 = store_2025.sort_values("Sales", ascending=False)
    
    st.dataframe(store_2025, use_container_width=True)

# ==============================
# TAB 3: Inventory Management
# ==============================
with tab3:
    st.subheader("Inventory Status")
    
    # Inventory overview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        critical_items = len(df_inventory[df_inventory["Stock_Status"] == "Critical"])
        st.metric("⚠️ Critical Stock Items", critical_items)
    
    with col2:
        adequate_items = len(df_inventory[df_inventory["Stock_Status"] == "Adequate"])
        st.metric("✅ Adequate Stock Items", adequate_items)
    
    with col3:
        excess_items = len(df_inventory[df_inventory["Stock_Status"] == "Excess"])
        st.metric("📦 Excess Stock Items", excess_items)
    
    # Stock status by store
    fig8 = px.bar(
        df_inventory,
        x="Store",
        y="Current_Stock",
        color="Stock_Status",
        title="Current Stock Levels by Store",
        barmode="stack"
    )
    st.plotly_chart(fig8, use_container_width=True)
    
    # Low stock alerts
    st.subheader("⚠️ Low Stock Alerts")
    low_stock = df_inventory[df_inventory["Current_Stock"] < df_inventory["Reorder_Level"]]
    
    if not low_stock.empty:
        st.warning(f"{len(low_stock)} products are below reorder level!")
        st.dataframe(low_stock, use_container_width=True)
    else:
        st.success("All products have adequate stock levels!")
    
    # Stock by product
    fig9 = px.bar(
        df_inventory,
        x="Product",
        y="Current_Stock",
        color="Store",
        title="Stock Levels by Product",
        barmode="group"
    )
    st.plotly_chart(fig9, use_container_width=True)

# ==============================
# TAB 4: Payment Trends
# ==============================
with tab4:
    st.subheader("Payment Method Analysis")
    
    # Payment method distribution over time
    payment_trend = df_filtered.groupby(["Year", "Payment_Method"])["Sales"].sum().reset_index()
    
    fig10 = px.bar(
        payment_trend,
        x="Year",
        y="Sales",
        color="Payment_Method",
        title="Payment Method Trends",
        barmode="group",
        text_auto=True
    )
    st.plotly_chart(fig10, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Payment distribution (latest year)
        payment_2025 = df_filtered[df_filtered["Year"] == 2025].groupby("Payment_Method")["Sales"].sum()
        
        fig11 = px.pie(
            values=payment_2025.values,
            names=payment_2025.index,
            title=f"Payment Distribution (2025)",
            hole=0.3
        )
        st.plotly_chart(fig11, use_container_width=True)
    
    with col2:
        # Cash vs Non-Cash trend
        cash_vs_non = df_filtered.groupby(["Year", "Payment_Type"])["Sales"].sum().reset_index()
        
        fig12 = px.area(
            cash_vs_non,
            x="Year",
            y="Sales",
            color="Payment_Type",
            title="Cash vs Non-Cash Sales Trend",
            markers=True
        )
        st.plotly_chart(fig12, use_container_width=True)
    
    # Payment by store
    store_payment = df_filtered.groupby(["Store", "Payment_Type"])["Sales"].sum().reset_index()
    
    fig13 = px.bar(
        store_payment,
        x="Store",
        y="Sales",
        color="Payment_Type",
        title="Payment Methods by Store",
        barmode="group"
    )
    st.plotly_chart(fig13, use_container_width=True)

# ==============================
# TAB 5: Insights & Reports
# ==============================
with tab5:
    st.subheader("Key Business Insights")
    
    # Top performing categories
    st.markdown("### 🏆 Top Performing Categories")
    top_categories = df_filtered.groupby("Category")["Sales"].sum().nlargest(5).reset_index()
    
    fig14 = px.bar(
        top_categories,
        x="Category",
        y="Sales",
        title="Top 5 Categories by Sales",
        color="Sales",
        text_auto=True
    )
    st.plotly_chart(fig14, use_container_width=True)
    
    # Best selling products
    st.markdown("### 🛍️ Best Selling Products")
    top_products = df_filtered.groupby("Product")["Quantity"].sum().nlargest(10).reset_index()
    
    fig15 = px.bar(
        top_products,
        x="Quantity",
        y="Product",
        orientation="h",
        title="Top 10 Products by Quantity Sold",
        color="Quantity"
    )
    st.plotly_chart(fig15, use_container_width=True)
    
    # Seasonal patterns
    st.markdown("### 📅 Seasonal Sales Patterns")
    seasonal = df_filtered.groupby("Month")["Sales"].sum().reset_index()
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    seasonal["Month"] = pd.Categorical(seasonal["Month"], categories=month_order, ordered=True)
    seasonal = seasonal.sort_values("Month")
    
    fig16 = px.line(
        seasonal,
        x="Month",
        y="Sales",
        title="Seasonal Sales Pattern (All Years Combined)",
        markers=True,
        line_shape="spline"
    )
    st.plotly_chart(fig16, use_container_width=True)
    
    # Strategic recommendations
    st.markdown("### 📋 Strategic Recommendations")
    
    recommendations = [
        "**Digital Payment Promotion** - M-Pesa and card payments now represent 70%+ of transactions. Consider loyalty rewards for digital payments.",
        "**Stock Optimization** - Review reorder levels for frequently out-of-stock items, especially in high-performing stores.",
        "**Store Expansion** - Downtown and Westside stores are top performers. Consider expanding these locations.",
        "**Category Focus** - Meat & Seafood and Fresh Produce are highest margin categories. Increase floor space for these.",
        "**Peak Season Planning** - December and April show 40% sales spikes. Plan inventory and staffing accordingly."
    ]
    
    for rec in recommendations:
        st.info(rec)
    
    # Sales forecast suggestion
    st.markdown("### 📈 Sales Growth Trajectory")
    sales_by_year = df_filtered.groupby("Year")["Sales"].sum().reset_index()
    
    fig17 = px.scatter(
        sales_by_year,
        x="Year",
        y="Sales",
        title="3-Year Sales Growth",
        trendline="ols",
        markers=True
    )
    st.plotly_chart(fig17, use_container_width=True)

# ==============================
# DATA DOWNLOAD
# ==============================
st.markdown("---")
st.subheader("📎 Export Data")

csv = df_filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Sales Data as CSV",
    data=csv,
    file_name="liz_supermarket_sales.csv",
    mime="text/csv"
)

with st.expander("View Raw Sales Data"):
    st.dataframe(df_filtered.head(200), use_container_width=True)

# Footer
st.markdown("---")
st.caption("📌 Liz Supermarket Dashboard | Sales Analytics 2023-2025 | Powered by Streamlit")
