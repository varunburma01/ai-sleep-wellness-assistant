"""Run: streamlit run app.py."""
import os
import streamlit as st
from assistant import WellnessAssistant, DemoProvider, OpenAIProvider, InputError, ProviderError
st.set_page_config(page_title='Wellness Chat Prototype')
st.title('Sleep & Wellness Chat')
st.caption('Educational prototype; not medical advice. Do not enter private medical or identifying information.')
mode=st.radio('Provider',['Mock demo (no API requests)','Live OpenAI API (requires configured key and model)'])
if st.session_state.get('mode')!=mode:
    provider=DemoProvider() if mode.startswith('Mock') else OpenAIProvider(os.getenv('OPENAI_API_KEY'),os.getenv('OPENAI_MODEL'))
    st.session_state.chat=WellnessAssistant(provider); st.session_state.mode=mode
chat=st.session_state.chat
if mode.startswith('Mock'): st.info('Mock responses test the interface only, not the AI model.')
else: st.warning('Your text will be sent to the configured OpenAI API. API charges may apply.')
if st.button('Clear conversation'): chat.reset()
for turn in chat.history:
    with st.chat_message(turn['role']): st.write(turn['content'])
if message:=st.chat_input('Ask a general wellness question'):
    try:
        chat.ask(message); st.rerun()
    except (InputError,ProviderError) as e: st.error(str(e))
