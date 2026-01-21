import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv('vehicles_us.csv') # leer los datos

st.title('Encuentra tu auto ideal')
st.header('Podras analizar la base de datos de autos con los cuales contamos y tomar una decision inteligente.')

st.write('Base de datos automotriz')
st.dataframe(car_data)     

st.subheader('Filtra segun tu presupuesto')

max_price = st.slider(
    'Presupuesto máximo ($)',
    int(car_data['price'].min()),
    int(car_data['price'].max()),
    int(car_data['price'].max())
)

min_year = st.slider(
    'Año mínimo del vehículo',
    int(car_data['model_year'].min()),
    int(car_data['model_year'].max()),
    int(car_data['model_year'].min())
)

filtered_data = car_data[(car_data['price'] <= max_price) & (car_data['model_year'] >= min_year)]

st.subheader('Tu siguiente auto se encuentra aqui.')
st.dataframe(filtered_data[['price','model_year', 'model', 'condition','odometer']])

st.subheader('Relación precio vs kilometraje')

scatter_fig = px.scatter(
    filtered_data,
    x='odometer',
    y='price',
    color='model_year',
    hover_name='model',
    title='Precio vs Kilometraje'
)

st.plotly_chart(scatter_fig, use_container_width=True)

