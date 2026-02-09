import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

st.title("📊 E-Commerce Traffic & Funnel Dashboard")

# Load data
df = pd.read_csv("data/cleaned.csv")

# ================= OVERVIEW =================
st.sidebar.title("Filters")

city = st.sidebar.multiselect("Select City", df['city'].unique())
membership = st.sidebar.multiselect("Membership", df['membership'].unique())

temp = df.copy()

if city:
    temp = temp[temp['city'].isin(city)]

if membership:
    temp = temp[temp['membership'].isin(membership)]

st.header("Overview KPIs")

c1, c2, c3 = st.columns(3)

c1.metric("Total Customers", len(temp))
c2.metric("Avg Spend", round(temp['total_spend'].mean(),2))
c3.metric("Loyal Customers", temp['is_loyal'].sum())

# ================= FUNNEL =================

st.header("Customer Funnel")

funnel = pd.DataFrame({
'stage':['Visitor','Interested','Engaged','Buyer','Loyal'],
'users':[350,350,350,267,110]
})

fig = px.funnel(funnel, x='users', y='stage')
st.plotly_chart(fig)

# ================= BEHAVIOR =================

st.header("Behavior Analysis")

fig1 = px.box(temp, x='membership', y='total_spend',
              title="Spend vs Membership")
st.plotly_chart(fig1)

fig2 = px.scatter(temp, x='items', y='total_spend',
                  color='membership',
                  title="Items vs Spend")
st.plotly_chart(fig2)

fig3 = px.bar(temp, x='satisfaction', y='total_spend',
              title="Satisfaction Impact")
st.plotly_chart(fig3)

# ================= CITY =================

st.header("City Performance")

city_perf = temp.groupby('city')['total_spend'].mean().reset_index()

fig4 = px.bar(city_perf, x='city', y='total_spend',
              title="Avg Spend by City")
st.plotly_chart(fig4)

# ================= ML PREDICTION =================

st.header("Predict Loyalty")

model = joblib.load("loyal_model.pkl")

age = st.number_input("Age", 25, 60, 30)
items = st.number_input("Items", 1, 30, 10)
rating = st.slider("Rating", 1.0, 5.0, 4.0)
spend = st.number_input("Total Spend", 100, 2000, 700)
days = st.number_input("Days Since Purchase", 1, 100, 20)
discount = st.selectbox("Discount", [0,1])

engagement = items * rating

input_data = pd.DataFrame([[age,items,rating,spend,days,discount,engagement]],
columns=['age','items','avg_rating','total_spend',
         'days_last_purchase','discount','engagement'])

if st.button("Predict"):
    p = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]

    if p==1:
        st.success(f"Loyal Customer (prob: {round(prob,2)})")
    else:
        st.warning(f"Not Loyal (prob: {round(prob,2)})")



st.header("Business Metrics")

buyer_rate = round(len(temp[temp['total_spend']>500]) / len(temp) * 100,2)
loyal_rate = round(len(temp[temp['is_loyal']==1]) / len(temp) * 100,2)

st.write("Buyer Rate:", buyer_rate, "%")
st.write("Loyal Rate:", loyal_rate, "%")
st.header("Key Insights")

st.write("""
• Gold members spend 2x more than Bronze  
• Discounts reduce average spend  
• Engagement is strongest loyalty driver  
• 157 users lost between Buyer → Loyal
""")
