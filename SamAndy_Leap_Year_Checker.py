
import streamlit as st

st.title("🗓️ SamAndy's Leap Year Checker")

st.write("Welcome to SamAndy's Leap Year Checker!")
st.write("Enter any year below to find out if it is a leap year.")

year = st.number_input("Enter a year:",
    min_value=1,
    step=1)

if st.button("Check Year"):

    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        st.success(f"{year} is a LEAP YEAR! 🎉")

    else:
        st.error(f"{year} is NOT a leap year.")