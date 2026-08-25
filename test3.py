import streamlit as st
import requests

     # عنوان اپلیکیشن
st.title("Ollama Request Sender")

# ورودی کاربر
user_input = st.text_input("Enter your text:")

if st.button("Send Request"):
# آدرس IP و پورت سیستم اول را وارد کنید
    url = 'http://192.168.1.20:11434/api'  # مثال: http://192.168.1.100:8080/api

    # ارسال درخواست به Ollama
    response = requests.post(url, json={'input': user_input})

# نمایش پاسخ
    if response.status_code == 200:
        st.success("Response from Ollama:")
        st.json(response.json())
    else:
        st.error(f"Error: {response.status_code}")