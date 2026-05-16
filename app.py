import streamlit as st
from src.graph_builder import load_graph
from src.agent import run_agent

st.set_page_config(page_title="Clinical AI Assistant", layout="wide")

st.title("💊 Clinical Decision Support Agent")

st.warning("⚠️ This is not medical advice. Consult a doctor.")

# Load graph
@st.cache_resource
def load_data():
    return load_graph()

G = load_data()

st.success(f"Graph loaded with {len(G.nodes())} nodes and {len(G.edges())} edges")

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Input
user_input = st.chat_input("Describe symptoms, medications, or ask anything...")

if user_input:
    # Store user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    # Run agent
    response = run_agent(user_input, G)

    # Store response
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)