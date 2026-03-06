import os
import shutil
import streamlit as st

import config
from engine import configure_settings, build_chat_engine


st.set_page_config(page_title="ISL Research Assistant", layout="wide")

st.markdown("""
<style>
.stApp {
    background-color: #0a192f;
    color: #ffffff;
}
[data-testid="stChatMessageContent"] p,
[data-testid="stChatMessageContent"] li,
[data-testid="stChatMessageContent"] span {
    color: #ffffff;
    font-weight: 400;
    font-size: 1.05rem;
}
[data-testid="stChatMessageContent"] strong {
    color: #00d4ff;
    font-weight: 700;
}
.stChatMessage {
    background-color: #172a45;
    border: 1px solid #30363d;
    border-radius: 12px;
    margin-bottom: 10px;
}
h1, h2, h3 {
    color: #00d4ff;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize(top_k: int):
    configure_settings()
    return build_chat_engine(top_k)


with st.sidebar:
    st.title("Search Settings")
    search_mode = st.radio("Search Depth:", ["Fast (3 chunks)", "Deep (10 chunks)"])
    top_k       = config.TOP_K_FAST if search_mode == "Fast (3 chunks)" else config.TOP_K_DEEP

    st.divider()
    if st.button("Clear Cache and Re-index"):
        if os.path.exists(config.PERSIST_DIR):
            shutil.rmtree(config.PERSIST_DIR)
        st.cache_resource.clear()
        st.rerun()


chat_engine = initialize(top_k)

st.title("ISL Research Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role":    "assistant",
            "content": "Welcome to the ISL Research Hub. Ask me anything about your papers."
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about the research papers"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing papers..."):
            response = chat_engine.chat(prompt)
            st.markdown(response.response)
            st.session_state.messages.append({
                "role":    "assistant",
                "content": response.response
            })
