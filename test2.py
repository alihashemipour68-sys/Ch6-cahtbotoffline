import streamlit as st
import requests
import json

OLLAMA_URL = "http://192.168.1.20:11434/api/generate"
OLLAMA_LIST_URL = "http://192.168.1.20:11434/api/tags"
MODEL_NAME = "qwen2.5-coder:7b"

st.set_page_config(
    page_title="Offline AI Chat",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Offline Qwen ChatBot")

# بررسی مدل‌های موجود
def get_available_models():
    try:
        response = requests.get(OLLAMA_LIST_URL)
        if response.status_code == 200:
            models = response.json().get("models", [])
            return [model["name"] for model in models]
        return []
    except:
        return []

# نمایش لیست مدل‌ها در صورت بروز خطا
def show_model_error():
    st.error(f"❌ مدل '{MODEL_NAME}' پیدا نشد!")
    available_models = get_available_models()
    if available_models:
        st.info(f"📋 مدل‌های موجود: {', '.join(available_models)}")
        st.write("برای نصب مدل، در ترمینال اجرا کنید:")
        st.code(f"ollama pull {MODEL_NAME}", language="bash")
    else:
        st.warning("⚠️ امکان اتصال به Ollama وجود ندارد. مطمئن شوید که Ollama روی سیستم شماره 2 اجرا می‌شود.")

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
            # خطای 404 یعنی مدل پیدا نشد
            if response.status_code == 404:
                answer = f"❌ مدل '{MODEL_NAME}' روی سیستم شماره 2 نصب نیست!\n\n"
                available_models = get_available_models()
                if available_models:
                    answer += f"📋 مدل‌های موجود: {', '.join(available_models)}\n\n"
                answer += "💡 برای نصب مدل، در ترمینال سیستم شماره 2 اجرا کنید:\n"
                answer += f"```bash\nollama pull {MODEL_NAME}\n```"
            else:
                answer = f"خطا: {response.status_code}\n\n{response.text}"

    except Exception as e:
        answer = f"❌ خطای اتصال: {str(e)}\n\n"
        answer += "💡 مطمئن شوید:\n"
        answer += "1. Ollama روی سیستم شماره 2 در حال اجراست\n"
        answer += f"2. آدرس {OLLAMA_URL} صحیح است\n"
        answer += "3. فایروال اجازه اتصال می‌دهد"

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )