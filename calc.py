import streamlit as st
import math

# Page config
st.set_page_config(page_title="Calculator", layout="centered")
st.title("🧮 Calculator App")

# Initialize session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar for history
with st.sidebar:
    st.header("📋 History")
    if st.session_state.history:
        if st.button("🗑️ Clear History"):
            st.session_state.history = []
            st.rerun()
        for i, calc in enumerate(st.session_state.history, 1):
            st.text(f"{i}. {calc}")
    else:
        st.info("No calculations yet!")

# Main calculator
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("First Number", value=0.0, format="%.3f")

with col2:
    operator = st.selectbox("Operator", ["+", "-", "*", "/", "//", "%", "**", "√"])

if operator != "√":
    with col1:
        num2 = st.number_input("Second Number", value=0.0, format="%.3f")
else:
    num2 = 0

# Calculate button
if st.button("Calculate", type="primary", use_container_width=True):
    try:
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                st.error("❌ Cannot divide by zero!")
            else:
                result = num1 / num2
        elif operator == "//":
            if num2 == 0:
                st.error("❌ Cannot divide by zero!")
            else:
                result = num1 // num2
        elif operator == "%":
            result = num1 % num2
        elif operator == "**":
            result = num1 ** num2
        elif operator == "√":
            if num1 < 0:
                st.error("❌ Cannot take square root of negative number!")
            else:
                result = math.sqrt(num1)
        
        if operator != "√":
            result = round(result, 3)
            calc_text = f"{num1} {operator} {num2} = {result}"
        else:
            result = round(result, 3)
            calc_text = f"√{num1} = {result}"
        
        st.session_state.history.insert(0, calc_text)
        st.success(f"✅ Result: **{result}**")
        
    except Exception as e:
        st.error(f"❌ Error: {e}")

# Footer
st.divider()
st.caption("Made with ❤️ using Streamlit")
