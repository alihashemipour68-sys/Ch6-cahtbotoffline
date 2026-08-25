import streamlit as st

import utils_07

st.title('Chatbot Project In Streamlit')

if 'messages' not in st.session_state:
    st.session_state['messages'] = [{'role':'ai',
                                 'content':'How can i Help You'}]

for msg in st.session_state['messages']:
    st.chat_message(msg['role']).write(msg['content'])

prompt = st.chat_input('enter your prompt')
model = 'qwen2.5-coder:7b'
forbidden_context = ['war', 'policy']
flag = False
if prompt:

    st.chat_message('user').write(prompt)
    st.session_state['messages'].append({'role':'user',
                            'content':prompt})
    for item in forbidden_context:
        if item in prompt:
            st.chat_message('ai').write('I Can Not Answer to this question')
            st.session_state['messages'].append({'role':'ai',
                                'content':'I Can Not Answer to this question'})
            flag = True
            break

    if (not flag):
    
        new_prompt = 'give me answer with example  and emoji and shapes and description' + prompt 
        with st.spinner('Generating response ...'):
            answer = utils_07.call_ollama_model(model, new_prompt)

        st.chat_message('ai').write(answer)
        st.session_state['messages'].append({'role':'ai',
                                'content':answer})
    
