import streamlit as st 
import google.generativeai as genai
import os
import pandas as pd
import numpy as np
from dotenv import load_dotenv
load_dotenv()

#CONFIGURE THE API KEY

key_variable=os.getenv('GOOGLE_API_KEY')
genai.configure(api_key=key_variable)

#SET UP OUR PAGE

st.title('HEALTH ASSISTANT FOR FITNESS 🤖')
st.header('This page will help us to get information for fitness using BMI value')

st.subheader('STREAMLIT is WORKING............ ')


st.sidebar.subheader('Height')
height=st.sidebar.text_input('Enter the Height in meters:')

st.sidebar.subheader('Weight')
weight=st.sidebar.text_input('Enter the Weight in Kgs:')    

#calculating BMI values

try:
    height=pd.to_numeric(height)
    weight=pd.to_numeric(weight)
    if height > 0 and weight >0:
        bmi=weight/(height**2)
        st.sidebar.success(f'BMI value is {round(bmi,4)}')
    else:
        st.sidebar.write('Please enter a postive value')
except:
    st.sidebar.info('Please enter a postive value')
    

input=st.text_input('Ask your question here 🔍')

submit=st.button('Click here 👈')

model=genai.GenerativeModel('gemini-2.5-flash')
    
def generate_result(bmi,input):
    if input is not None:
        prompt=f''' 
        Your are health assistant now so you need to get results based on the fitness or other health related 
        questions.
        Use the bmi{round(bmi,4)} for suggestion.
        You can suggest some diet to be followed and also some fitness exercise to the user,
        if any medication or medicine related question areasked always mention that 
        'Check with the nearby doctors for the medication'    
        '''
        result=model.generate_content(input+prompt)
    
    return result.text

if submit:
    with st.spinner('Result is loading  ↻'):
        response=generate_result(bmi,input)
    st.markdown(':green[result]')
    st.write(response)    
