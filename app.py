import streamlit as st
import google.generativeai as genai
api_key=st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)
st.title("My Secure Gemini App")
user_input=st.text_input("Ask Gemini anything:")
if st.button("Send") and user_input:
    with st.spinner("Thinking..."):
        try:
            model=genai.GenerativeModel("gemini-1.5-flash")
            response=model.generate_content(user_input)
            st.write(response.text)
        except Exception as e:
            st.error(f"Error: {e}")
