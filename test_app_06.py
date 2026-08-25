import streamlit as st
import time

# prompt = st.chat_input('enter your message')
# if prompt:
#     st.write(prompt)

# user_msg = st.chat_message('user').write('pormpt of user')
# ai_msg = st.chat_message('ai').write('AI answer')

# with st.spinner('In progress ....'):
#     time.sleep(5)

# st.write('Finish')
counter = 0
if 'counter' not in st.session_state:
    st.session_state['counter'] = 0

if st.button('ADD'):
    st.session_state['counter'] +=1
    st.write(f'counter: {st.session_state['counter']}')

# st.session_state
