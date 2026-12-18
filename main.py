
import streamlit as st
import anthropic

st.set_page_config(
    page_title="KHATRI AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 KHATRI AI")
st.caption("Your Personal AI Assistant")

api_key = st.secrets.get("ANTHROPIC_API_KEY", "")

if not api_key:
    st.warning("API key setup is required.")
    st.stop()

client = anthropic.Anthropic(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask KHATRI AI anything...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("KHATRI AI is thinking..."):
            response = client.messages.create(
                model="claude-sonnet-4-5",
                max_tokens=1024,
                messages=st.session_state.messages
            )
            answer = response.content[0].text
            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
