# -*- coding: utf-8 -*-
"""
Created on Sat Sep 20 13:33:04 2025

@author: akash kumar
"""

import numpy as np
import pickle
import streamlit as st

loaded_model=pickle.load(open("C:/Users/akash kumar/Downloads/Machine Learning/trained_model.sav","rb"))

def diabetes_prediction(input_data):
    input_data=(4,110,92,0,0,37.6,0.191,30) 
    inp_arr=np.asarray(input_data)
    in_reshape=inp_arr.reshape(1,-1)
    prediction=loaded_model.predict(in_reshape)
    print(prediction)


    if (prediction[0]==0):
      print('The person is not diabetic')
    else:
      print('The person is diabetic')
      
      
      
def main():
    st.title("Diabetes Prediction Webapp")    
    
    Pregnancies = st.text_input("No of Pregnancies")
    Glucose = st.text_input("Glucose Level")
    BloodPressure = st.text_input("Blood Presure Range")
    SkinThickness = st.text_input("SKin Thickness Range")
    Insulin = st.text_input("Insulin Level")
    BMI = st.text_input("BMI Level")
    DiabetesPedigreeFunction = st.text_input("Diabetes Pedigree Function Level")
    Age = st.text_input("Age")
    
    
    diagnosis =''
    
    if st.button('Diabetes Test Result'):
        diagnosis=diabetes_prediction([Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age])
        
        st.success(diagnosis)
        

if __name__ == '__main__':
    main()