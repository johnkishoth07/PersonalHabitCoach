import streamlit as st
import joblib

import numpy as np
import pandas as pd




st.title("My AI HABIT COACH")


st.write("Enter your habit details below")


@st.cache_resource
def load_model():
    return joblib.load("habit_instructor.pkl")

model = load_model()


Sleep_Hours = st.number_input("Sleep_Hours", min_value=0.0,max_value = 24.0)
Steps= st.number_input("Steps Walked", min_value=0, max_value=10000)
Calories_Burned= st.number_input("Calories Burned",min_value=0.0)
Water_Intake_ml = st.number_input("Water_intake(ml)",min_value=0.0)


if st.button("Analyze My Habits"):

    input_data = pd.DataFrame({
        "Sleep_Hours" :[Sleep_Hours],
        "Steps": [Steps],
        "Calories_Burned" :[Calories_Burned],
        "Water_Intake_ml" :[Water_Intake_ml]
    })

    prediction = model.predict(input_data)[0]

    st.subheader("YOUR BODY SITUATION:")
    st.write("HEALTH SCORE:", prediction)


    if prediction == 0:
        st.success("YOUR BODY IN DANGER SITUATION SO DAILY SLEEP ABOVE 8 HOURS ,DAILY WALK ABOVE 5000 STEPS AND DO EXERCISE AND DRINK LOT OF WATER .BE CAREFUL")
    elif prediction ==1:
        st.success ("Unhealthy pattern please improe it")
    elif prediction ==2:
        st.success("Average habit for you and improve your self")
    elif prediction == 3:
        st.success("VERY GOOD BUT YOU CAN IMPROVE YOURSELF !")
    elif prediction ==4:
        st.success("EXELLENT LIFE STYLE,KEEP IT UP !")
    else:
        st.write("ok")



