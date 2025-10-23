import pandas as pd


data = {
    'Date': pd.date_range(start='2023-01-01', periods=30, freq='D'),
    'Region': ['North', 'South', 'East', 'West'] * 7 + ['North', 'South'],
    'Product': ['A', 'B', 'C'] * 10,
    'Sales': [2500 + (i % 5) * 200 for i in range(30)],
    'Discount': [5, 10, 0, 5, 15] * 6,
    'Profit': [500 + (i % 4) * 100 for i in range(30)]
}

df = pd.DataFrame(data)
df['Month'] = df['Date'].dt.month_name()
# total sale and profit by region
grp=df.groupby('Region')[['Sales','Profit']].sum()
# - Top 3 products by average profit
avg_profit=df.groupby('Product')['Profit'].mean()
top3=avg_profit.sort_values(ascending=False).head(5)
print(top3)
# - Monthly sales trend
# grp by month and sum of sales:
month_sale=df.groupby('Month')['Sales'].sum()
disc=df.groupby('Month')['Sales'].sum()
print(month_sale)

# - Discount impact on profit
disc=df.groupby('Discount')['Profit'].sum()
print(disc)


# 📈 Visualization
# - Bar chart: Monthly sales
# - Pie chart: Sales by region
# - Line chart: Profit trend over time
# 📤 Export
# - Save cleaned data to Excel
# - Export summary tables for dashboard use

# 💡 Bonus Enhancements
# - Add a second DataFrame with product categories and merge it
# - Use .pivot_table() for multi-dimensional summaries
# - Apply interpolation to estimate missing sales

# 🧠 What You’ll Learn
# - Real-world data cleaning and grouping
# - Dashboard-ready summaries
# - Efficient Pandas workflows
# - How to structure recruiter-friendly projects



print(grp)
