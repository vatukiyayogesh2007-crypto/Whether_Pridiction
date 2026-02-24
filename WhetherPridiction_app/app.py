import streamlit as st
import numpy as np 
import pandas as pd 
import joblib

model = joblib.load("model.pkl")
pipeline = joblib.load("pipeline.pkl")


st.set_page_config(page_title= "Whether Forecasting")

st.title("Whether Pridiction")
st.write("Enter Below details ")

st.number_input()