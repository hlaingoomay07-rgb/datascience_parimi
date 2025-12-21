import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title='Sales Dasboard creation...........',layout='wide')
st.write("Sales Data Analysis")

df=pd.read_csv('../dataset/supermarket_sales - Sheet1.csv')

print(df.head())
print(df.columns)

#------------------Side bar Data Entry----------------------------------

st.sidebar.header("Data Entry")
filtered_df=df.copy()