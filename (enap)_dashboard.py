# Letra b) 
import pandas as pd
import plotly.express as px
import streamlit as st
# Letra c)
st.set_page_config(page_title="DashCovid", layout="wide")
# Letra d)
df = pd.read_csv('WHO_time_series.csv')
# Letra e)
st.title("DASHCOVID: Um Dashboard sobre os Dados de COVID-19 - 2020")


# Questão 2, letra a) 
df['Date_reported'] = pd.to_datetime(df['Date_reported'])

# Letra b)
fig1 = px.line(df, x = 'Date_reported', y = 'Cumulative_cases',
color = 'Country', title = 'Número de Casos Acumulados de Covid-19 por País')
fig1.update_layout(xaxis_title = 'Data', yaxis_title = 'Número de Casos')


# Questão 3 
st.plotly_chart(fig1, width='stretch')


# Questão 4 
data = pd.Timestamp('2020-07-31')
filtro = df.query('(Country == "Brazil" or Country == "United States of America" or Country == "India") and Date_reported == @data')

fig2 = px.pie(filtro,values='Cumulative_deaths',names='Country',title='Número de Mortes Acumuladas de Covid-19 - BRAZIL X EUA X India')

st.plotly_chart(fig2, width='stretch')
