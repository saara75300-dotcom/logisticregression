%%writefile app.py
import streamlit as st
import pickle
import numpy as np

# Load the trained model
# Make sure 'logistic_regression_model.pkl' is in the same directory as this app.py file
with open('logistic_regression_model.pkl', 'rb') as file:
    model = pickle.load(file)

st.title('Diabetes Prediction App')
st.write('Enter the patient details to get a diabetes prediction.')

# Input fields for features
age = st.number_input('Age', min_value=1, max_value=120, value=25)
mass = st.number_input('Mass (BMI)', min_value=10.0, max_value=70.0, value=25.0, format="%.2f")
insulin = st.number_input('Insulin', min_value=0, max_value=900, value=0)
plasma = st.number_input('Plasma Glucose', min_value=0, max_value=200, value=100)

if st.button('Predict'):
    # Prepare the input data for prediction
    input_data = np.array([[age, mass, insulin, plasma]])
    
    # Make prediction
    prediction = model.predict(input_data)
    
    # Display the result
    if prediction[0] == 'tested_positive':
        st.error('Prediction: Tested Positive for Diabetes')
    else:
        st.success('Prediction: Tested Negative for Diabetes')

