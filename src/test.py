import streamlit as st
import requests

OLLAMA_URL = "http://192.168.1.20:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:7b"

st.set_page_config(
    page_title="Offline AI Chat",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Offline Qwen ChatBot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("سوال خود را وارد کنید ...")

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=300
        )

        print("Status Code:", response.status_code)
        print("Response Text:", response.text)

        if response.status_code == 200:

            answer = response.json()["response"]

        else:

            answer = f"خطا: {response.status_code}\n\n{response.text}"

    except Exception as e:

        answer = str(e)

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )