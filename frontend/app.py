import streamlit as st
import requests
st.title("House price predction")

col1,col2=st.columns(2)
with col1:
    person=st.text_input("Name")
with col2:
    Ph_no=st.number_input("phone number",min_value=0,max_value=9999999999)
col1,col2,col3,col4,col5=st.columns(5)
with col1:
    bedrooms=st.number_input("bedrooms",min_value=0,max_value=10)
with col2:
    bathrooms=st.number_input("bathrooms",min_value=0.0,max_value=10.0)
with col3:
    sqft_living=st.number_input("sqft_living",min_value=0,max_value=10000)
with col4:
    sqft_lot=st.number_input("sqft_lot",min_value=0,max_value=10000)
with col5:
    floors=st.number_input("floors",min_value=0.0,max_value=10.0)

col6,col7,col8,col9=st.columns(4)
with col6:
    waterfront=st.number_input("waterfront")
with col7:
    view=st.number_input("view")
with col8:
    condition=st.selectbox("condition",[1,2,3])
with col9:
    sqft_above=st.number_input("sqft_above",min_value=0,max_value=10000)


click=st.button("submit")
if click:
    data={
        "bedrooms":bedrooms,
        "bathrooms":bathrooms,
        "sqft_living":sqft_living,
        "sqft_lot":sqft_lot,
        "floors":floors,
        "waterfront":waterfront,
        "view":view,
        "condition":condition,
        "sqft_above":sqft_above
    }
    try:
        response=requests.post("http://127.0.0.1:5000/",json=data)
        result=response.json()
        st.title(result["price"])
    except Exception as e:
        st.error(e)
