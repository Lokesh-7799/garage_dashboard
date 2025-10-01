import pandas as pd
import streamlit as st
import plotly.express as px

# Load data
df = pd.read_excel("garage_data_20houses.xlsx", engine='openpyxl')

st.title("Garage Door Openings Dashboard")

# Select House
house = st.selectbox("Select House", df['House_ID'].unique())

# Filter data for selected house
house_data = df[df['House_ID'] == house]

# Transform wide to long format
house_long = house_data.melt(
    id_vars=['House_ID', 'Address'], 
    value_vars=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], 
    var_name='Day', 
    value_name='Garage Openings'
)

# Plot
fig = px.bar(house_long, x='Day', y='Garage Openings', title=f'Garage Door Openings for {house}')
st.plotly_chart(fig)
