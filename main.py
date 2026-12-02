
import streamlit as st

import streamlit as st

# App Title
st.title("Tayyaba's BMI Calculator")
st.write("Welcome to My BMI Calculator")

# Weight Input
weight = st.number_input("Enter your weight (in kgs)", min_value=0.0)

# Height Format
status = st.radio(
    "Select your height format:",
    ("cms", "meters", "feet")
)

# Height Input
if status == "cms":
    height = st.number_input("Centimeters", min_value=0.0)
    height_m = height / 100

elif status == "meters":
    height_m = st.number_input("Meters", min_value=0.0)

else:
    height = st.number_input("Feet (decimal)", min_value=0.0)
    height_m = height / 3.28

# Calculate BMI
if st.button("Calculate BMI"):

    if weight > 0 and height_m > 0:

        bmi = weight / (height_m ** 2)

        st.success(f"Your BMI Index is: {bmi:.2f}")

        # BMI Categories (adult educational example)
        if bmi < 16:
            st.error("You are Extremely Underweight")

        elif bmi < 18.5:
            st.warning("You are Underweight")

        elif bmi < 25:
            st.success("Healthy")

        elif bmi < 30:
            st.warning("Overweight")

        else:
            st.error("Extremely Overweight")

    else:
        st.error("Please enter valid weight and height.")

st.write("Created by Tayyaba")

