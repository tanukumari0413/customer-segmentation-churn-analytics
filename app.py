import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Customer Segmentation & Churn Analytics",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Customer Segmentation & Churn Analytics")

st.write("Welcome to the European Banking Customer Churn Dashboard!")

#load dataset
df = pd.read_csv("cleaned_bank_data.csv")

# ----------------------------
# Sidebar Filters
# ----------------------------
st.sidebar.header("Filter Customers")

selected_geo = st.sidebar.multiselect(
    "Select Geography",
    options=df["Geography"].unique(),
    default=df["Geography"].unique()
)

selected_gender = st.sidebar.multiselect(
    "Select Gender",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

selected_active = st.sidebar.multiselect(
    "Active Member",
    options=df["IsActiveMember"].unique(),
    default=df["IsActiveMember"].unique()
)

# Apply Filters
filtered_df = df[
    (df["Geography"].isin(selected_geo)) &
    (df["Gender"].isin(selected_gender)) &
    (df["IsActiveMember"].isin(selected_active))
]
#show dataset preview

st.subheader("Filtered Customer Dataset")
st.dataframe(filtered_df.head())

#show dataset information
# ----------------------------
# KPI Section
# ----------------------------
st.subheader("Key Performance Indicators")

# Calculate KPIs
total_customers = len(filtered_df)
churned_customers = filtered_df["Exited"].sum()
churn_rate = (churned_customers / total_customers) * 100
active_customers = filtered_df["IsActiveMember"].sum()

# Display KPI Cards
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Customers", total_customers)

with col2:
    st.metric("Churned Customers", churned_customers)

with col3:
    st.metric("Churn Rate", f"{churn_rate:.2f}%")

with col4:
    st.metric("Active Members", active_customers)

#ADDING THE CHART
# ----------------------------
# Geography-wise Churn Analysis
# ----------------------------
st.subheader("Geography-wise Churn Analysis")

# Calculate churn rate by geography
geo_churn = (
    filtered_df.groupby("Geography")["Exited"]
    .mean()
    .sort_values(ascending=False) * 100
)

# Create bar chart
fig, ax = plt.subplots(figsize=(6,4))

ax.bar(geo_churn.index, geo_churn.values)
ax.set_xlabel("Geography")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Geography")

# Display chart
st.pyplot(fig)

#AGE GROUP CHURN ANALYSIS
# ----------------------------
# Age Group Churn Analysis
# ----------------------------
st.subheader("Age Group Churn Analysis")

# Calculate churn rate by age group
age_churn = (
    filtered_df.groupby("AgeGroup")["Exited"]
    .mean() * 100
)

# Create bar chart
fig, ax = plt.subplots(figsize=(6,4))

ax.bar(age_churn.index, age_churn.values)
ax.set_xlabel("Age Group")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Age Group")

st.pyplot(fig)

# ----------------------------
# Tenure Group Churn Analysis
# ----------------------------
st.subheader("Tenure Group Churn Analysis")

tenure_churn = (
    filtered_df.groupby("TenureGroup")["Exited"]
    .mean() * 100
)

fig, ax = plt.subplots(figsize=(6,4))

ax.bar(tenure_churn.index, tenure_churn.values)
ax.set_xlabel("Tenure Group")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Tenure Group")

st.pyplot(fig)

#Tenure Group Churn Analysis

#This analysis compares churn rates among new, mid-term, and long-term customers. 
# Understanding tenure-based churn helps the bank identify at which stage customers are most likely to leave and enables better customer retention planning.

# ----------------------------
# Credit Score Band Churn Analysis
# ----------------------------
st.subheader("Credit Score Band Churn Analysis")

credit_churn = (
    filtered_df.groupby("CreditScoreBand")["Exited"]
    .mean() * 100
)

fig, ax = plt.subplots(figsize=(6,4))
ax.bar(credit_churn.index, credit_churn.values)

ax.set_xlabel("Credit Score Band")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Credit Score Band")

st.pyplot(fig)

#Credit Score Band Analysis

#This visualization compares churn rates across low, medium, and high credit score customers. 
#It helps determine whether customers with weaker financial profiles are more likely to leave the bank.

# ----------------------------
# High-Value Customer Analysis
# ----------------------------
st.subheader("High-Value Customer Analysis")

# High-value customers (Balance >= 100000)
high_value = filtered_df[filtered_df["Balance"] >= 100000]

total_high_value = len(high_value)
high_value_churn = high_value["Exited"].sum()

if total_high_value > 0:
    high_value_churn_rate = (high_value_churn / total_high_value) * 100
else:
    high_value_churn_rate = 0

#showing kpi cards
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("High Value Customers", total_high_value)

with col2:
    st.metric("High Value Churn", high_value_churn)

with col3:
    st.metric("High Value Churn Rate", f"{high_value_churn_rate:.2f}%")

st.subheader("Premium Customer Details")

st.dataframe(
    high_value[
        [
            "Geography",
            "Gender",
            "Age",
            "Balance",
            "EstimatedSalary",
            "Exited"
        ]
    ].head(10)
)

st.info("""
### Business Insight

High-value customers contribute significantly to the bank's revenue.

Monitoring churn within this segment helps identify potential revenue loss and enables targeted retention strategies for premium customers.
""")

st.subheader("Balance Segment Churn Analysis")

balance_churn = (
    filtered_df.groupby("BalanceSegment")["Exited"]
    .mean() * 100
)

fig, ax = plt.subplots(figsize=(6,4))

ax.bar(balance_churn.index, balance_churn.values)

ax.set_xlabel("Balance Segment")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Balance Segment")

st.pyplot(fig)

st.write("""
**Insight:**
This chart compares churn rates across different balance segments.
It helps identify whether customers with higher balances are more likely to leave the bank.
""")

st.subheader("Gender-wise Churn Analysis")

gender_churn = (
    filtered_df.groupby("Gender")["Exited"]
    .mean() * 100
)

fig, ax = plt.subplots(figsize=(5,4))

ax.bar(gender_churn.index, gender_churn.values)
ax.set_xlabel("Gender")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Gender")

st.pyplot(fig)

st.write("""
**Insight:**
This chart compares churn rates between male and female customers.
It helps identify whether gender influences customer churn.
""")

st.subheader("Active vs Inactive Customer Churn")

activity = (
    filtered_df.groupby("IsActiveMember")["Exited"]
    .mean() * 100
)

activity.index = ["Inactive", "Active"]

fig, ax = plt.subplots(figsize=(5,4))

ax.bar(activity.index, activity.values)
ax.set_xlabel("Customer Status")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Customer Activity")

st.pyplot(fig)

st.write("""
**Insight:**
Inactive customers generally have a higher probability of churn than active customers.
This insight helps banks focus on customer engagement strategies.
""")

# ----------------------------
# Salary vs Balance Analysis
# ----------------------------
st.subheader("Salary vs Balance Analysis")

fig, ax = plt.subplots(figsize=(7,5))

churned = filtered_df[filtered_df["Exited"] == 1]
retained = filtered_df[filtered_df["Exited"] == 0]
ax.scatter(
    retained["EstimatedSalary"],
    retained["Balance"],
    alpha=0.5,
    label="Retained"
)

ax.scatter(
    churned["EstimatedSalary"],
    churned["Balance"],
    alpha=0.5,
    label="Churned"
)
ax.set_xlabel("Estimated Salary")
ax.set_ylabel("Balance")
ax.set_title("Salary vs Balance")

ax.legend()

st.pyplot(fig)

st.write("""
**Insight:**

This scatter plot compares customers' salary and account balance.
It helps identify whether churn is more common among customers with higher balances, higher salaries, or specific financial profiles.
""")


# ----------------------------
# Overall Churn Distribution
# ----------------------------
st.subheader("Overall Customer Churn Distribution")

churn_counts = filtered_df["Exited"].value_counts()

labels = ["Retained", "Churned"]

fig, ax = plt.subplots(figsize=(5,5))
ax.pie(
    churn_counts,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title("Customer Churn Distribution")

st.pyplot(fig)
st.write("""
**Insight:**

This chart shows the percentage of customers who stayed with the bank versus those who exited.
It provides a quick overview of the overall churn level.
""")

# ----------------------------
# Geography vs Age Group Churn Analysis
# ----------------------------
st.subheader("Geography vs Age Group Churn Analysis")

geo_age = (
    filtered_df.groupby(["Geography", "AgeGroup"])["Exited"]
    .mean()
    .unstack() * 100
)

fig, ax = plt.subplots(figsize=(8,5))

geo_age.plot(kind="bar", ax=ax)
ax.set_xlabel("Geography")
ax.set_ylabel("Churn Rate (%)")
ax.set_title("Churn Rate by Geography and Age Group")

st.pyplot(fig)

st.write("""
**Insight:**

This analysis compares churn rates across different age groups within each country.
It helps identify which customer segments are at the highest risk in France, Germany, and Spain.
""")

# ----------------------------
# Top 10 Highest Balance Customers
# ----------------------------
st.subheader("Top 10 Highest Balance Customers")

top_balance = filtered_df.sort_values(
    by="Balance",
    ascending=False
)

st.dataframe(
     top_balance[
        [
            "Geography",
            "Gender",
            "Age",
            "Balance",
            "EstimatedSalary",
            "Exited"
        ]
    ].head(10)
)

st.write("""
         **Insight:**

These customers hold the highest account balances.
Retaining them is important because they contribute significantly to the bank's financial value.
""")


#SUMMARY :

st.header("Executive Summary")

st.success("""
### Key Findings

• Customer churn varies across different geographical regions.
• Age, tenure, and credit score significantly influence churn behavior.

• High-value customers contribute substantial financial value, making their retention critical.

• Inactive customers exhibit higher churn rates compared to active customers.

• Balance and salary analysis helps identify financially valuable customers at risk of leaving.

### Recommendation

The bank should implement targeted retention campaigns focusing on:
- High-value customers
- Inactive customers
- High-risk geographical regions
- Customers with low credit scores
""")



# ----------------------------
# Download Filtered Dataset
# ----------------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv,
    file_name="filtered_customer_data.csv",
    mime="text/csv"
)



st.markdown("---")

st.markdown(
    """
### 🏦 Customer Segmentation & Churn Pattern Analytics

**Developed by:** Tanu Kumari

**Internship Project**

**Technology Used:** Python | Pandas | Matplotlib | Streamlit

**Dataset:** European Banking Customer Churn Dataset
"""
)

