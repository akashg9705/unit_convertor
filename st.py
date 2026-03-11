import streamlit as st

st.set_page_config(page_title="Unit Converter")

st.title("🔄 Unit Converter")

# ---- Length Converter ----
def length_converter(choice, value):

    if choice == "Kilometers → Meters":
        return value * 1000, "meters"

    elif choice == "Meters → Kilometers":
        return value / 1000, "kilometers"

    elif choice == "Meters → Centimeters":
        return value * 100, "centimeters"


# ---- Weight Converter ----
def weight_converter(choice, value):

    if choice == "Kilograms → Grams":
        return value * 1000, "grams"

    elif choice == "Grams → Kilograms":
        return value / 1000, "kg"

    elif choice == "Kilograms → Pounds":
        return value * 2.20462, "pounds"


# ---- Temperature Converter ----
def temperature_converter(choice, value):

    if choice == "Celsius → Fahrenheit":
        return (value * 9/5) + 32, "°F"

    elif choice == "Fahrenheit → Celsius":
        return (value - 32) * 5/9, "°C"


# Category selection
category = st.selectbox(
    "Choose Conversion Category",
    ["Length", "Weight", "Temperature"]
)

value = st.number_input("Enter Value", value=0.0)

# ---- Length UI ----
if category == "Length":

    option = st.selectbox(
        "Choose Conversion",
        [
            "Kilometers → Meters",
            "Meters → Kilometers",
            "Meters → Centimeters"
        ]
    )

    if st.button("Convert"):
        result, unit = length_converter(option, value)
        st.success(f"Result: {result} {unit}")


# ---- Weight UI ----
elif category == "Weight":

    option = st.selectbox(
        "Choose Conversion",
        [
            "Kilograms → Grams",
            "Grams → Kilograms",
            "Kilograms → Pounds"
        ]
    )

    if st.button("Convert"):
        result, unit = weight_converter(option, value)
        st.success(f"Result: {result} {unit}")


# ---- Temperature UI ----
elif category == "Temperature":

    option = st.selectbox(
        "Choose Conversion",
        [
            "Celsius → Fahrenheit",
            "Fahrenheit → Celsius"
        ]
    )

    if st.button("Convert"):
        result, unit = temperature_converter(option, value)
        st.success(f"Result: {result} {unit}")