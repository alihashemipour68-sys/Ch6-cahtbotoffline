import streamlit as st

import time


prompt=st.chat_input('Enter Your Message')









counter=0

if 'counter'not in st.session_state:
    st.session_state['counter']=0

if st.button('ADD'):
    st.session_state['counter']+=1
    st.write(f'counter: {st.session_state['counter']}')

