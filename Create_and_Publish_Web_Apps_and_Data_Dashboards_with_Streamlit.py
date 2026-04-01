import streamlit as st
import pandas as pd

data = {
    'Series_1':[1,3,4,5,7],
    'Series_2':[10,30,40,100,250]
}

df = pd.DataFrame(data)

st.title('Our First Streamlit App')
st.subheader('Introducing Streamlit In Automate Everything With Python')
st.write('''
This is our First Web App!
Enjoy it! 
''')
st.write(df)
st.line_chart(df)
st.area_chart(df)

my_slider = st.slider('Celsius')
st.write(my_slider,'°C in Farenheit is',my_slider*9/5+32,'°F')